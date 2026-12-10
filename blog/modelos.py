# Clases principales del blog: Autor, Post y Blog

from blog.validaciones import validar_post


class Autor:
    """Una persona que escribe en el blog."""

    def __init__(self, nombre, bio, especialidad="", redes_sociales=None):
        self.nombre = nombre
        self.bio = bio
        self.especialidad = especialidad
        if redes_sociales is None:
            redes_sociales = []
        self.redes_sociales = redes_sociales

    def a_diccionario(self):
        """Convierte el autor a diccionario para poder guardarlo en JSON."""
        return {
            "nombre": self.nombre,
            "bio": self.bio,
            "especialidad": self.especialidad,
            "redes_sociales": self.redes_sociales
        }

    @classmethod
    def desde_diccionario(cls, datos):
        """Crea un objeto Autor a partir de un diccionario."""
        if not isinstance(datos, dict):
            raise ValueError("los datos del autor no son un diccionario")
        if "nombre" not in datos or "bio" not in datos:
            raise ValueError('al autor le falta "nombre" o "bio"')
        return cls(
            datos["nombre"],
            datos["bio"],
            datos.get("especialidad", ""),
            datos.get("redes_sociales", [])
        )


class Post:
    """Una publicación del blog."""

    def __init__(self, id, titulo, contenido, autor, tags, estado):
        # El autor tiene que ser un objeto Autor, no un texto (composición)
        if not isinstance(autor, Autor):
            raise TypeError("el autor tiene que ser un objeto Autor")
        self.id = id
        self.titulo = titulo
        self.contenido = contenido
        self.autor = autor
        self.tags = tags
        self.estado = estado

    def a_diccionario(self):
        """Convierte el post (y su autor) a diccionario."""
        return {
            "id": self.id,
            "titulo": self.titulo,
            "contenido": self.contenido,
            "autor": self.autor.a_diccionario(),
            "tags": self.tags,
            "estado": self.estado
        }

    @classmethod
    def desde_diccionario(cls, datos):
        """Crea un objeto Post a partir de un diccionario."""
        if not isinstance(datos, dict):
            raise ValueError("el post no es un diccionario")

        claves = ["id", "titulo", "contenido", "autor", "tags", "estado"]
        faltan = []
        for clave in claves:
            if clave not in datos:
                faltan.append(clave)
        if faltan:
            raise ValueError("faltan datos: " + ", ".join(faltan))

        autor = Autor.desde_diccionario(datos["autor"])
        return cls(
            datos["id"],
            datos["titulo"],
            datos["contenido"],
            autor,
            datos["tags"],
            datos["estado"]
        )


class Blog:
    """Maneja la lista de posts y las operaciones sobre ella."""

    def __init__(self, posts=None):
        if posts is None:
            posts = []
        self.posts = posts  # lista de objetos Post

    def obtener_posts(self):
        """Devuelve todos los posts cargados."""
        return self.posts

    def listar_posts(self, posts=None):
        """Muestra título, autor y estado. Si no recibe una lista, muestra todos."""
        if posts is None:
            posts = self.posts
        if len(posts) == 0:
            print("No hay posts para mostrar.")
            return
        for post in posts:
            print(f"- {post.titulo} | Autor: {post.autor.nombre} | Estado: {post.estado}")

    def buscar_por_titulo(self, termino):
        """Devuelve los posts cuyo título contiene el término (sin importar mayúsculas)."""
        termino = termino.lower()
        resultados = []
        for post in self.posts:
            if termino in str(post.titulo).lower():
                resultados.append(post)
        return resultados

    def filtrar_por_tag(self, tag):
        """Devuelve los posts que tienen ese tag (sin importar mayúsculas)."""
        tag = tag.lower()
        resultados = []
        for post in self.posts:
            if isinstance(post.tags, list):
                for t in post.tags:
                    if str(t).lower() == tag:
                        resultados.append(post)
                        break
        return resultados

    def siguiente_id(self):
        """Devuelve un id que todavía no esté usado."""
        mayor = 0
        for post in self.posts:
            if isinstance(post.id, int) and post.id > mayor:
                mayor = post.id
        return mayor + 1

    def crear_post(self, titulo, contenido, autor, tags, estado):
        """Crea un Post nuevo, lo valida y lo agrega a la lista."""
        post = Post(self.siguiente_id(), titulo, contenido, autor, tags, estado)
        es_valido, mensaje = validar_post(post)
        if not es_valido:
            raise ValueError(mensaje)
        self.posts.append(post)
        return post

    def validar_posts(self):
        """Valida todos los posts y muestra el resultado de cada uno."""
        if len(self.posts) == 0:
            print("No hay posts para validar.")
            return
        for post in self.posts:
            es_valido, mensaje = validar_post(post)
            if es_valido:
                print(f"Post {post.id}: válido")
            else:
                print(f"Post {post.id}: error - {mensaje}")

    def a_lista_de_diccionarios(self):
        """Convierte todos los posts a diccionarios para guardarlos en JSON."""
        lista = []
        for post in self.posts:
            lista.append(post.a_diccionario())
        return lista
