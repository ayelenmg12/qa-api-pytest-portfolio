import requests

url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url)
data = response.json()

assert response.status_code == 200
assert len(data) == 10
#data[5]["phone"] = ""

for user in data:
    assert user["name"] != "", f"bug en user: {user['id']}"
    assert user["email"] != "", f"bug en user: {user['id']}"
    assert user["phone"] != "" , f"bug en user: {user['id']}"



def test_validar_lista_posts():
    url = "https://jsonplaceholder.typicode.com/posts"
    response = requests.get(url)
    data = response.json() # Esto es una lista []

    # Primero validamos el total (la longitud de la lista)
    assert len(data) == 100, f"Error: Se esperaban 100 posts, pero hay {len(data)}"

    # Ahora recorremos la lista
    for post in data:
        # 1. Validamos que el userId sea un número entero
        assert type(post["userId"]) is int, f"Error: userId no es entero en post id {post['id']}"
        
        # 2. RETO: Valida que el 'id' sea un número entero (int)
        assert type(post["id"]) is int, f"Error: id no es entero en {post['id']}"

        # 3. RETO: Valida que el 'title' sea un texto (str)
        assert type(post["title"]) is str, f"Error: title no es string en {post['id']}"



def test_validar_comentarios():
    url = "https://jsonplaceholder.typicode.com/comments"
    response = requests.get(url)
    data = response.json()
    assert len(data) > 0 , "Error: la lista de comentarios esta vacia"

    for comment in data:
        assert type(comment["email"]) is str, f"Error: el email no es correcto {comment['id']}"
        assert "@" in comment["email"], f"Error: el formato no contiene @ en {comment['id']}"
        
