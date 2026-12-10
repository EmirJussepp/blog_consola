# Blog por consola

Sistema de blog que funciona en la consola de Python. Permite ver, buscar, filtrar, crear y validar posts, y guarda la información en un archivo `posts.json` para no perderla al cerrar el programa.

Es la continuación del blog que fui armando en los módulos anteriores, ahora con Programación Orientada a Objetos.

## Cómo ejecutarlo

Hace falta tener Python instalado. Desde la carpeta del proyecto (donde está `main.py`):

```
python main.py
```

## Menú

```
--- MENU DEL BLOG ---
1. Ver todos los posts
2. Buscar por titulo
3. Filtrar por tag
4. Crear nuevo post
5. Validar posts
6. Guardar posts en JSON
7. Salir
```

- La búsqueda y el filtrado no distinguen mayúsculas de minúsculas.
- Al crear un post se guarda automáticamente en `posts.json`.
- Los posts 4 y 5 tienen errores a propósito (uno tiene el contenido vacío y el otro un estado inválido) para poder probar la validación.

## Clases principales

Están en `blog/modelos.py`.

| Clase | Responsabilidad |
|---|---|
| `Autor` | Guarda los datos de quien escribe: nombre, bio, especialidad y redes sociales. |
| `Post` | Representa una publicación: id, título, contenido, autor, tags y estado. Su autor es un objeto `Autor`. |
| `Blog` | Tiene la lista de objetos `Post` y los métodos para listar, buscar, filtrar, crear y validar. |

`Autor` y `Post` tienen un método `a_diccionario()` y otro `desde_diccionario()` para convertir de objeto a diccionario y al revés.

## Cómo se carga y guarda la información

JSON no puede guardar objetos de Python directamente, por eso hay que convertirlos.

**Al iniciar el programa:**

1. `cargar_posts()` (en `blog/datos.py`) lee `posts.json`.
2. Cada diccionario se convierte en un objeto `Post` con su `Autor`.
3. Con esa lista, `main.py` crea el objeto `Blog`.

**Al guardar:**

1. El `Blog` convierte sus posts en una lista de diccionarios.
2. `guardar_posts()` escribe esa lista en `posts.json` con el módulo `json`.

## Manejo de errores

- Si `posts.json` no existe o está vacío, el blog empieza sin posts y el archivo se crea al guardar.
- Si el contenido no es válido o a un post le faltan datos, se muestra un aviso y se hace una copia en `posts_respaldo.json` para no perder el original.
- Si se escribe una opción incorrecta o se deja un campo vacío, el programa avisa y vuelve a preguntar.

## Estructura del proyecto

```
blog_consola/
├── main.py
├── README.md
├── posts.json
└── blog/
    ├── __init__.py
    ├── datos.py
    ├── menu.py
    ├── modelos.py
    ├── operaciones.py
    └── validaciones.py
```

| Archivo | Para qué sirve |
|---|---|
| `main.py` | Punto de entrada: carga los datos, crea el `Blog` y muestra el menú. |
| `posts.json` | Los posts guardados. |
| `blog/__init__.py` | Hace que la carpeta `blog` sea un paquete de Python. |
| `blog/modelos.py` | Las clases `Autor`, `Post` y `Blog`. |
| `blog/datos.py` | Carga y guarda `posts.json`. |
| `blog/menu.py` | Muestra el menú y pide los datos al usuario. |
| `blog/operaciones.py` | Conecta cada opción del menú con los métodos de `Blog`. |
| `blog/validaciones.py` | Reglas para validar un post. |

## Qué cambió respecto a la entrega anterior

- Los posts y el autor dejaron de ser diccionarios y ahora son objetos.
- La lógica de listar, buscar y filtrar pasó a ser parte de la clase `Blog`.
- Los datos ya no están escritos en el código: se leen y se guardan en `posts.json`.
- Se agregaron las opciones para crear un post y guardar.
