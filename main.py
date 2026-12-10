# Archivo principal del blog por consola: coordina las partes del sistema
# Cómo ejecutarlo (desde esta carpeta): python main.py

from blog.datos import cargar_posts, guardar_posts
from blog.menu import mostrar_menu
from blog.modelos import Blog
from blog.operaciones import (
    ver_posts,
    buscar_posts,
    filtrar_posts,
    crear_nuevo_post,
    validar,
)


def main():
    """Carga los posts, crea el blog y muestra el menú en bucle."""
    # Se cargan los posts del JSON y con ellos se crea el objeto Blog
    blog = Blog(cargar_posts())

    while True:
        opcion = mostrar_menu()

        if opcion is None:
            # El usuario escribió texto en lugar de un número
            continue

        if opcion == 1:
            ver_posts(blog)
        elif opcion == 2:
            buscar_posts(blog)
        elif opcion == 3:
            filtrar_posts(blog)
        elif opcion == 4:
            crear_nuevo_post(blog)
        elif opcion == 5:
            validar(blog)
        elif opcion == 6:
            guardar_posts(blog)
        elif opcion == 7:
            print("Gracias por usar el sistema del blog. ¡Hasta luego!")
            break
        else:
            print("Opción inválida, intenta de nuevo")


if __name__ == "__main__":
    main()
