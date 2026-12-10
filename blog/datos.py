# Carga y guardado de los posts en el archivo posts.json

import json
import shutil
from pathlib import Path

from blog.modelos import Post

# posts.json está en la carpeta principal del proyecto, al lado de main.py
ARCHIVO_POSTS = Path(__file__).parent.parent / "posts.json"
ARCHIVO_RESPALDO = Path(__file__).parent.parent / "posts_respaldo.json"


def respaldar_archivo():
    """Copia posts.json antes de que se pueda sobrescribir un archivo con errores."""
    try:
        shutil.copy(ARCHIVO_POSTS, ARCHIVO_RESPALDO)
        print(f"Se guardó una copia del archivo original en {ARCHIVO_RESPALDO.name}.")
    except OSError as error:
        print(f"No se pudo hacer la copia de respaldo: {error}")


def cargar_posts():
    """Lee posts.json y devuelve una lista de objetos Post.
    Si hay algún problema, avisa y el programa sigue funcionando."""
    try:
        with open(ARCHIVO_POSTS, "r", encoding="utf-8-sig") as archivo:
            texto = archivo.read()
    except FileNotFoundError:
        print("No se encontró posts.json. El blog empieza sin posts.")
        return []
    except (OSError, UnicodeDecodeError) as error:
        print(f"No se pudo leer posts.json: {error}")
        return []

    if texto.strip() == "":
        print("El archivo posts.json está vacío. El blog empieza sin posts.")
        return []

    try:
        datos = json.loads(texto)
    except json.JSONDecodeError as error:
        print(f"posts.json no es un JSON válido (línea {error.lineno}).")
        respaldar_archivo()
        return []

    if not isinstance(datos, list):
        print("posts.json no tiene el formato esperado (una lista de posts).")
        respaldar_archivo()
        return []

    # Cada diccionario se convierte de nuevo en un objeto Post
    posts = []
    hubo_errores = False
    for numero, diccionario in enumerate(datos, start=1):
        try:
            posts.append(Post.desde_diccionario(diccionario))
        except ValueError as error:
            print(f"No se pudo cargar el post número {numero}: {error}")
            hubo_errores = True

    if hubo_errores:
        respaldar_archivo()

    return posts


def guardar_posts(blog):
    """Guarda los posts del blog en posts.json. Devuelve True si pudo guardar."""
    try:
        # Primero se arma el texto: si algo no se puede convertir, el archivo no se toca
        texto = json.dumps(blog.a_lista_de_diccionarios(), ensure_ascii=False, indent=4)
        with open(ARCHIVO_POSTS, "w", encoding="utf-8") as archivo:
            archivo.write(texto)
    except TypeError as error:
        print(f"No se pudo guardar: hay un dato que no se puede pasar a JSON ({error}).")
        return False
    except OSError as error:
        print(f"No se pudo escribir posts.json: {error}")
        return False

    print(f"Posts guardados en posts.json ({len(blog.obtener_posts())} en total).")
    return True
