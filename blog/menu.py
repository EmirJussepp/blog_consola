# Menú y manejo de input() con el usuario

from blog.validaciones import ESTADOS_POST


def mostrar_menu():
    """Muestra el menú y devuelve la opción elegida como número.
    Si el usuario escribe algo que no es un número, avisa y devuelve None."""
    print("\n--- MENU DEL BLOG ---")
    print("1. Ver todos los posts")
    print("2. Buscar por titulo")
    print("3. Filtrar por tag")
    print("4. Crear nuevo post")
    print("5. Validar posts")
    print("6. Guardar posts en JSON")
    print("7. Salir")
    try:
        opcion = int(input("Elegí una opción: "))
        return opcion
    except ValueError:
        # int() falla si el texto no es un número, así el programa no se cierra
        print("Opción inválida: tenés que escribir un número.")
        return None


def pedir_texto(mensaje):
    """Pide un dato y lo vuelve a pedir mientras esté vacío."""
    while True:
        texto = input(mensaje).strip()
        if texto != "":
            return texto
        print("Este campo no puede estar vacío.")


def pedir_tags():
    """Pide los tags separados por comas y devuelve una lista."""
    while True:
        texto = pedir_texto("Tags (separados por comas): ")
        tags = []
        for tag in texto.split(","):
            if tag.strip() != "":
                tags.append(tag.strip())
        if tags:
            return tags
        print("Tenés que escribir al menos un tag.")


def pedir_estado():
    """Pide el estado hasta que sea uno de los permitidos."""
    while True:
        estado = pedir_texto(f"Estado ({', '.join(ESTADOS_POST)}): ").lower()
        if estado in ESTADOS_POST:
            return estado
        print("Ese estado no es válido.")
