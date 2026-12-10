# Reglas de validación de los posts

# Tupla con los estados posibles de un post (valores fijos)
ESTADOS_POST = ("borrador", "publicado", "archivado")


def es_texto_valido(valor):
    """Devuelve True si el valor es un texto y no está vacío."""
    return isinstance(valor, str) and valor.strip() != ""


def validar_post(post):
    """Revisa que los datos de un objeto Post sean correctos.
    Devuelve una tupla: (True, "") si está bien, o (False, "mensaje del error") si no."""
    if not isinstance(post.id, int):
        return False, "el id no es un número"

    if not es_texto_valido(post.titulo):
        return False, "el título está vacío o no es texto"

    if not es_texto_valido(post.contenido):
        return False, "el contenido está vacío o no es texto"

    if not es_texto_valido(post.autor.nombre):
        return False, "el autor no tiene nombre"

    if not isinstance(post.tags, list):
        return False, "los tags no son una lista"

    if post.estado not in ESTADOS_POST:
        return False, f'el estado "{post.estado}" no es válido'

    return True, ""
