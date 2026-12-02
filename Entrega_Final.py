import sqlite3

# Nombre del archivo de la base de datos local SQLite
DB_NAME = "inventario.db"


def conectar_db():
    """Crea la conexión a la base de datos y genera la tabla si no existe."""
    # Si 'inventario.db' no existe, sqlite3.connect() lo crea automáticamente
    conexion = sqlite3.connect(DB_NAME)
    cursor = conexion.cursor()

    # Crea la tabla 'productos' con las 6 columnas solicitadas
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            descripcion TEXT,
            cantidad INTEGER NOT NULL,
            precio REAL NOT NULL,
            categoria TEXT
        )
    """)

    conexion.commit()
    return conexion


def registrar_producto():
    """Solicita los datos al usuario y guarda un nuevo producto en la BD."""
    print("\n--- Registrar Nuevo Producto ---")
    nombre = input("Nombre del producto: ").strip()
    while not nombre:
        print("El nombre es obligatorio.")
        nombre = input("Nombre del producto: ").strip()

    descripcion = input("Descripción (opcional): ").strip()

    try:
        cantidad = int(input("Cantidad disponible: "))
        precio = float(input("Precio unitario: ").replace(",", "."))
        if cantidad < 0 or precio < 0:
            print("Error: La cantidad y el precio no pueden ser negativos.")
            return
    except ValueError:
        print("Error: Debes ingresar valores numéricos válidos para cantidad y precio.")
        return

    categoria = input("Categoría (opcional): ").strip()

    conexion = conectar_db()
    try:
        cursor = conexion.cursor()
        # Marcadores '?' para evitar inyección SQL
        cursor.execute("""
            INSERT INTO productos (nombre, descripcion, cantidad, precio, categoria)
            VALUES (?, ?, ?, ?, ?)
        """, (nombre, descripcion, cantidad, precio, categoria))
        conexion.commit()
        print(f"Producto '{nombre}' registrado con éxito (ID: {cursor.lastrowid}).")
    except sqlite3.Error as error:
        conexion.rollback()
        print(f"Error al registrar producto: {error}")
    finally:
        conexion.close()


def mostrar_productos():
    """Trae todos los productos de la BD y los muestra en la terminal."""
    print("\n--- Listado de Productos ---")
    conexion = conectar_db()
    try:
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM productos")
        productos = cursor.fetchall()

        if not productos:
            print("El inventario está vacío.")
            return

        for prod in productos:
            id_prod, nombre, descripcion, cantidad, precio, categoria = prod
            print(
                f"ID: {id_prod} | Nombre: {nombre} | Desc: {descripcion or '-'} | "
                f"Cant: {cantidad} | Precio: ${precio:.2f} | Cat: {categoria or '-'}"
            )
    except sqlite3.Error as error:
        print(f"Error al mostrar productos: {error}")
    finally:
        conexion.close()


def actualizar_producto():
    """Actualiza todos los datos de un producto existente buscando por su ID."""
    print("\n--- Actualizar Producto por ID ---")
    try:
        id_prod = int(input("Ingresá el ID del producto a actualizar: "))
    except ValueError:
        print("Error: El ID debe ser un número entero.")
        return

    conexion = conectar_db()
    try:
        cursor = conexion.cursor()

        # Buscamos el producto actual para mostrar sus valores y conservar los que no cambien
        cursor.execute("SELECT * FROM productos WHERE id = ?", (id_prod,))
        producto = cursor.fetchone()

        if not producto:
            print(f"No se encontró ningún producto con el ID {id_prod}.")
            return

        _, nombre_actual, desc_actual, cant_actual, precio_actual, cat_actual = producto

        print("\nDejá el campo vacío y presioná Enter para mantener el valor actual.")

        nuevo_nombre = input(f"Nombre [{nombre_actual}]: ").strip()
        if not nuevo_nombre:
            nuevo_nombre = nombre_actual

        nueva_desc = input(f"Descripción [{desc_actual or '-'}]: ").strip()
        if not nueva_desc:
            nueva_desc = desc_actual

        cant_input = input(f"Cantidad [{cant_actual}]: ").strip()
        if cant_input:
            try:
                nueva_cantidad = int(cant_input)
                if nueva_cantidad < 0:
                    print("Error: La cantidad no puede ser negativa.")
                    return
            except ValueError:
                print("Error: La cantidad debe ser un número entero válido.")
                return
        else:
            nueva_cantidad = cant_actual

        precio_input = input(f"Precio [{precio_actual}]: ").strip().replace(",", ".")
        if precio_input:
            try:
                nuevo_precio = float(precio_input)
                if nuevo_precio < 0:
                    print("Error: El precio no puede ser negativo.")
                    return
            except ValueError:
                print("Error: El precio debe ser un número válido.")
                return
        else:
            nuevo_precio = precio_actual

        nueva_cat = input(f"Categoría [{cat_actual or '-'}]: ").strip()
        if not nueva_cat:
            nueva_cat = cat_actual

        cursor.execute("""
            UPDATE productos
            SET nombre = ?, descripcion = ?, cantidad = ?, precio = ?, categoria = ?
            WHERE id = ?
        """, (nuevo_nombre, nueva_desc, nueva_cantidad, nuevo_precio, nueva_cat, id_prod))
        conexion.commit()

        # rowcount indica cuántas filas fueron modificadas
        if cursor.rowcount > 0:
            print(f"Producto con ID {id_prod} actualizado correctamente.")
        else:
            print(f"No se pudo actualizar el producto con ID {id_prod}.")
    except sqlite3.Error as error:
        conexion.rollback()
        print(f"Error al actualizar producto: {error}")
    finally:
        conexion.close()


def eliminar_producto():
    """Elimina un producto de la BD mediante su ID."""
    print("\n--- Eliminar Producto ---")
    try:
        id_prod = int(input("Ingresá el ID del producto a eliminar: "))
    except ValueError:
        print("Error: El ID debe ser un número entero.")
        return

    conexion = conectar_db()
    try:
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM productos WHERE id = ?", (id_prod,))
        conexion.commit()

        # Verificamos con rowcount si se eliminó algún registro
        if cursor.rowcount > 0:
            print(f"Producto con ID {id_prod} eliminado correctamente.")
        else:
            print(f"No se encontró ningún producto con el ID {id_prod}.")
    except sqlite3.Error as error:
        conexion.rollback()
        print(f"Error al eliminar producto: {error}")
    finally:
        conexion.close()


def buscar_producto():
    """Busca un producto por ID y lo muestra en pantalla."""
    print("\n--- Buscar Producto por ID ---")
    try:
        id_prod = int(input("Ingresá el ID del producto a buscar: "))
    except ValueError:
        print("Error: El ID debe ser un número entero.")
        return

    conexion = conectar_db()
    try:
        cursor = conexion.cursor()
        # La coma en (id_prod,) asegura que sea una tupla de un elemento
        cursor.execute("SELECT * FROM productos WHERE id = ?", (id_prod,))
        producto = cursor.fetchone()

        if producto:
            id_p, nombre, descripcion, cantidad, precio, categoria = producto
            print("\nProducto encontrado:")
            print(
                f"ID: {id_p} | Nombre: {nombre} | Descripción: {descripcion or '-'} | "
                f"Cantidad: {cantidad} | Precio: ${precio:.2f} | Categoría: {categoria or '-'}"
            )
        else:
            print(f"No existe ningún producto con el ID {id_prod}.")
    except sqlite3.Error as error:
        print(f"Error al buscar producto: {error}")
    finally:
        conexion.close()


def reporte_bajo_stock():
    """Pide un límite al usuario y muestra los productos con cantidad menor o igual a ese límite."""
    print("\n--- Reporte de Bajo Stock ---")
    try:
        limite = int(input("Ingresá el límite máximo de stock: "))
        if limite < 0:
            print("Error: El límite no puede ser negativo.")
            return
    except ValueError:
        print("Error: Ingresá un número entero válido.")
        return

    conexion = conectar_db()
    try:
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM productos WHERE cantidad <= ?", (limite,))
        productos = cursor.fetchall()

        if not productos:
            print(f"No hay productos con stock menor o igual a {limite}.")
            return

        print(f"\nProductos con stock <= {limite}:")
        for prod in productos:
            id_p, nombre, descripcion, cantidad, precio, categoria = prod
            print(
                f"ID: {id_p} | Nombre: {nombre} | Cantidad: {cantidad} | "
                f"Precio: ${precio:.2f} | Categoría: {categoria or '-'}"
            )
    except sqlite3.Error as error:
        print(f"Error al generar el reporte: {error}")
    finally:
        conexion.close()


def menu():
    """Menú principal interactivo de la aplicación."""
    # Nos aseguramos de que la base de datos y la tabla existan al arrancar
    conexion = conectar_db()
    conexion.close()

    while True:
        print("\n===================================")
        print("   SISTEMA DE GESTIÓN DE INVENTARIO")
        print("===================================")
        print("1. Registrar producto")
        print("2. Mostrar todos los productos")
        print("3. Actualizar producto por ID")
        print("4. Eliminar producto")
        print("5. Buscar producto por ID")
        print("6. Reporte de bajo stock")
        print("7. Salir")
        print("===================================")

        opcion = input("Elegí una opción (1-7): ").strip()

        if opcion == "1":
            registrar_producto()
        elif opcion == "2":
            mostrar_productos()
        elif opcion == "3":
            actualizar_producto()
        elif opcion == "4":
            eliminar_producto()
        elif opcion == "5":
            buscar_producto()
        elif opcion == "6":
            reporte_bajo_stock()
        elif opcion == "7":
            print("¡Hasta Luego! Cerrando el Programa...")
            break
        else:
            print("Opción inválida. Por favor, ingresá un número del 1 al 7.")


# Punto de entrada del script
if __name__ == "__main__":
    menu()
