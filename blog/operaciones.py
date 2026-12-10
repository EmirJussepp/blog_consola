# Une cada opción del menú con los métodos de la clase Blog

from blog.datos import guardar_posts
from blog.menu import pedir_texto, pedir_tags, pedir_estado
from blog.modelos import Autor


def ver_posts(blog):
    """Opción 1: muestra todos los posts."""
    print("\nPosts disponibles:")
    blog.listar_posts()


def buscar_posts(blog):
    """Opción 2: busca posts por título."""
    termino = pedir_texto("Buscar por titulo: ")
    resultados = blog.buscar_por_titulo(termino)
    if resultados:
        print("\nResultados de la búsqueda:")
        blog.listar_posts(resultados)
    else:
        print("No se encontraron posts con ese título.")


def filtrar_posts(blog):
    """Opción 3: filtra posts por tag."""
    tag = pedir_texto("Filtrar por tag: ")
    resultados = blog.filtrar_por_tag(tag)
    if resultados:
        print(f"\nPosts con el tag {tag}:")
        blog.listar_posts(resultados)
    else:
        print("No hay posts con ese tag.")


def crear_nuevo_post(blog):
    """Opción 4: pide los datos, crea el post y lo guarda."""
    print("\n--- Nuevo post ---")
    titulo = pedir_texto("Título: ")
    contenido = pedir_texto("Contenido: ")
    nombre = pedir_texto("Nombre del autor: ")
    bio = pedir_texto("Bio del autor: ")
    tags = pedir_tags()
    estado = pedir_estado()

    autor = Autor(nombre, bio)
    try:
        post = blog.crear_post(titulo, contenido, autor, tags, estado)
    except ValueError as error:
        print(f"No se pudo crear el post: {error}")
        return

    print(f'Post "{post.titulo}" creado con el id {post.id}.')
    guardar_posts(blog)


def validar(blog):
    """Opción 5: valida todos los posts."""
    print("\nResultado de la validación:")
    blog.validar_posts()
