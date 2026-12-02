# 🐍 Sistema de Gestión de Inventario con Python y SQLite

En este directorio se documenta el desarrollo de una aplicación de consola en Python orientada a la gestión integral de inventario con persistencia local en base de datos relacional (`SQLite`), aplicando validación de entrada de datos, manejo de excepciones y consultas seguras.

---

## 🚀 Alcance del Sistema (Ecosistema CRUD y Reportes)

* **Registro de Productos:** Alta de ítems con validación de campos obligatorios (`nombre`), tipos numéricos (`cantidad`, `precio`) y restricción de valores negativos.
* **Consulta y Búsqueda:** Listado completo del inventario y búsqueda individual por `ID` con formato legible en consola.
* **Actualización Inteligente:** Modificación por `ID` conservando automáticamente los valores actuales cuando el usuario deja campos en blanco.
* **Eliminación Segura:** Borrado de registros por `ID` verificando filas afectadas mediante `rowcount`.
* **Reporte de Bajo Stock:** Filtrado dinámico de productos cuya cantidad sea menor o igual a un umbral definido por el usuario.

---

## 🛡️ Calidad de Código y Buenas Prácticas

* **Prevención de Inyección SQL:** Todas las operaciones de lectura y escritura utilizan consultas parametrizadas (`?`).
* **Integridad Transaccional:** Uso de `commit()` y `rollback()` ante errores de `sqlite3.Error`, garantizando el cierre seguro de conexiones (`finally`).
* **Cero Dependencias Externas:** Construido íntegramente con la biblioteca estándar de Python (`sqlite3`).

---

## 📂 Archivos y Recursos

* **Código fuente:** [`Entrega_Final.py`](./Entrega_Final.py)
* **Carpeta de respaldo y evidencias:** [Ver en Google Drive](https://drive.google.com/drive/folders/1N31F22ZQecE-ddwGdT21j5bvxUannl7H?usp=sharing)
