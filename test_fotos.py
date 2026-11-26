import requests

def test_validar_fotos():
    url = "https://jsonplaceholder.typicode.com/photos"

    response = requests.get(url)
    data = response.json()

    assert response.status_code == 200
    assert len(data) == 5000

    for photo in data:
    # 1. Validar albumId sea int
        assert type(photo["albumId"]) is int, f"Error: albumId no es un entero en id {photo['id']}"
        assert type(photo["url"]) is str, f"Error: la url no es un texto en id {photo['id']}"
        assert photo["url"].startswith("https"), f"Error: la URL no es segura en el id {photo['id']}"

def test_logica_posts():
    url = "https://jsonplaceholder.typicode.com/posts"
    response = requests.get(url)
    data = response.json()

    assert response.status_code == 200
    assert len(data) > 0
    for post in data:
        assert post["id"] > 0, f"Error: el id no fue positivo {post['id']}"
        assert len(post["title"]) > 0 , f"Error: el title esta vacio en {post['id']}"
        assert len(post["body"]) > 10 , f"Error: el body no es un texto largo en {post['id']}"

def test_seguridad_usuarios():
    url = "https://jsonplaceholder.typicode.com/users"
    response = requests.get(url)
    data = response.json()
    assert response.status_code == 200

    for user in data:
        assert type(user["name"]) is str, f"Error en campo name en id {user['id']}"
        assert len(user["name"]) > 0 ,f"Error: el campo name esta vacio en id {user['id']}"
        assert len(user["username"]) > 2, f"Error: el campo tiene menos de 3 caracteres en {user['id']}"
        assert type(user["address"]["city"]) is str, f"Error: En city id {user['id']}"
        assert type(user["address"]["geo"]["lat"]) is str, f"Error en lat id {user['id']}"

def test_validar_tareas():
    url = "https://jsonplaceholder.typicode.com/todos"
    response = requests.get(url)
    data = response.json()
    assert response.status_code == 200

    for todo in data:
        assert type(todo["id"]) is int, f"Error el numero no es entero en {todo['id']}"
        assert len(todo["title"]) > 1, f"Error no es un texto en {todo['id']}"
        assert type(todo["title"]) is str, f"Error el titulo no es texto en {todo['id']}"
        assert type(todo["completed"]) is bool, f"Error en el campo completed no es booleano en {todo['id']}"

import requests

def test_detalles_usuario_3():
    url = "https://jsonplaceholder.typicode.com/users/3"
    response = requests.get(url)
    data = response.json()

    # 1. Validar Status 200
    assert response.status_code == 200
    # 2. Validar que data["name"] es "Clementine Bauch"
    assert data["name"] == "Clementine Bauch" , f"Error: esperaba Clementine Bauch y llegó {data['name']}" 
    # 3. Validar que data["company"]["name"] es "Romaguera-Jacobson"
    assert data["company"]["name"] == "Romaguera-Jacobson" , f"Error se esperaba Romaguera - Jacobson y llegó {data['company']['name']}"
    # 4. Validar que el tipo de data["id"] es int
    assert type(data["id"]) is int, f"Error: el id {data['id']} no es un numero entero"

def test_verificar_usuario_10():
    url = "https://jsonplaceholder.typicode.com/posts/10"
    response = requests.get(url)
    data = response.json()
    assert response.status_code == 200
    assert type(data["userId"]) is int, f"Error se esperaba numero entero en {data['userId']}"
    assert data["id"] == 10, f"Error en {data['id']} se esperaba que sea 10"
    assert "optio" in data["title"], f"Error no se encontro 'optio en {data['title']}"

def test_auditoria_emails():
    url = "https://jsonplaceholder.typicode.com/users"
    response = requests.get(url)
    data = response.json()
    assert response.status_code == 200

    for user in data:
        assert type(user["email"]) is str , f"El email no es un texto en el ID {user['id']}"
        assert "@" in user["email"], f"El usuario {user['id']} no tiene correo valido."
        assert user["id"] > 0, f"El id {user['id']} no es un nro positivo"
       # 4. Username texto y no vacío
        assert type(user["username"]) is str, f"Username no es texto en ID {user['id']}"
        assert len(user["username"]) > 0, f"Username vacio en ID {user['id']}"


def test_auditoria_albums():
    url = "https://jsonplaceholder.typicode.com/albums"
    response = requests.get(url)
    data = response.json()
    assert response.status_code == 200

    for album in data:
        assert type(album["userId"]) is int, f"Error el usuario {album['userId']} no es un numero entero"
        assert type(album["title"]) is str, f"Error el texto en {album['id']} no es un string" 
        assert album["id"] != 999, f"Error, el id es {album['id']}"


def test_post_especifico_5():
    url = "https://jsonplaceholder.typicode.com/posts/5"
    response = requests.get(url)
    data = response.json()
    assert response.status_code == 200

    assert data["userId"] == 1, f"Error: el userid es {data['userId']}"
    assert type(data["title"]) is str, f"Error el titulo no es un texto"
    assert len(data["body"]) > 50 , f"Error el contenido es demasiado corto"
    assert data["id"] != 0 , f"Error: El id es igual a cero"

def test_auditoria_masiva_posts():
    url = "https://jsonplaceholder.typicode.com/posts"
    response = requests.get(url)
    data = response.json()
    assert response.status_code == 200

    for post in data:
        assert type(post["title"]) is str, f"Error el title en {post['title']} no es un texto"
        assert type(post["body"]) is str, f"Error el body en {post['body']} no es un texto"
        assert post["body"] != "error" , f"Error en ID {post['id']} "
        assert len(post["body"]) > 0 , f"Error: el body del post {post['id']} esta vacio"

def test_nombres_personalizados():
    url_uno = "https://jsonplaceholder.typicode.com/comments/1"
    response = requests.get(url_uno)
    comentario_unico = response.json()
    assert response.status_code == 200

    assert comentario_unico["id"] == 1 
    assert isinstance(comentario_unico["email"], str), f"Error: comentario unico no es un texto"

def test_bucle_con_nombres_nuevos():
    url_lista = "https://jsonplaceholder.typicode.com/comments?postId=1"
    lista_de_mensajes = requests.get(url_lista).json()

    for item in lista_de_mensajes:
        assert item["postId"] == 1
        assert type(item["id"]) == int 
        assert len(item["body"]) > 10

    def test_validar_usuario_y_direccion():
        url_api = "https://jsonplaceholder.typicode.com/users/5"
        data = requests.get(url_api).json()

        assert data["id"] == 5 
        assert type(data["username"]) == str
        assert data["address"]["city"] == "Roscoeview"
        assert type(data["company"]["name"]) == str 

def test_navegar_usuarios():
    url = "https://fakestoreapi.com/products/1"
    response = requests.get(url)
    data = response.json()
    assert response.status_code == 200

    assert type(data["price"])== float 
    assert data["rating"]["rate"] > 0
    assert type(data["rating"]["count"]) == int 

def test_practica_nombres_1():
    url = "https://jsonplaceholder.typicode.com/comments/1"

    response = requests.get(url)
    comentario_unico = response.json()

    assert comentario_unico["id"] == 1
    assert type(comentario_unico["email"]) is str 

def test_bucle_con_nombres_nuevos():
    url_lista = "https://jsonplaceholder.typicode.com/comments?postId=1"
    response = requests.get(url_lista)
    assert response.status_code == 200
    data = response.json()
    lista_de_mensajes = response.json()

    for item in lista_de_mensajes:
        assert item["postId"] == 1
        assert type(item["id"]) is int 
        assert len(item["body"]) > 10


def test_bucle_con_nombres_usuarios():
    url = "https://jsonplaceholder.typicode.com/users"

    response = requests.get(url)
    assert response.status_code == 200
    data = response.json()

    for user in data:
        assert type(user["id"]) is int
        assert "." in user["email"]
        assert type(user["address"]["city"]) is str
        assert type(user["address"]["geo"]["lat"]) is str

def test_crear_usuario():
    url = "https://jsonplaceholder.typicode.com/users"

    nuevo_usuario = {
    "name": "Aye QA",
    "username": "aye_tester",
    "email": "aye@ejemplo.com"

}

    response = requests.post(url, json=nuevo_usuario)
    assert response.status_code == 201

    data = response.json()
    assert data["name"] == "Aye QA"
    print(f"La api nos asignó el ID: {data['id']}")



def test_crear_producto():
    url = "https://jsonplaceholder.typicode.com/posts"

#creacion de diccionario, que terimna en userId
    nuevo_producto = {
        "title": "Zapatillas Nike",
        "body": "Zapatillas para correr azules",
        "userId": 99

    }

    #enviar el post
    response = requests.post(url, json=nuevo_producto)
    assert response.status_code == 201

    data = response.json()
    assert data["title"] == "Zapatillas Nike"

