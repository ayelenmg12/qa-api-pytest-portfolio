import pytest  # 1. Asegúrate de tener esta línea arriba del todo
import requests


# 2. Esta es la Fixture. Se pone ANTES de los tests.
@pytest.fixture
def url_posts():
    return "https://jsonplaceholder.typicode.com/posts"


# 3. Este es tu test modificado. Mira cómo recibe a 'url_posts'
def test_auditoria_masiva_posts(url_posts):
    # Ya no creas la variable 'url' a mano, usas la que te da la fixture
    response = requests.get(url_posts)
    data = response.json()

    assert response.status_code == 200

    for post in data:
        assert type(post["title"]) is str, (
            f"Error el title en {post['id']} no es un texto"
        )
        assert type(post["body"]) is str, (
            f"Error el body en {post['id']} no es un texto"
        )
        assert post["body"] != "error", f"Error en ID {post['id']}"
        