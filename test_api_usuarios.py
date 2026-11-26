import requests

def test_api_usuarios():
    url = "https://jsonplaceholder.typicode.com/users/1"
    response = requests.get(url)
    data = response.json()

    assert response.status_code == 200
    
    # Validamos que cada usuario tenga lo mínimo necesario

        # Si un assert falla, Pytest te dirá exactamente en qué ID falló
    assert data["id"] == 1, f"Error: se esperaba id 1 pero no se obtuvo {data['id']}"
    assert data["username"] == "Bret", f"Error: el username deberia ser Bret y es {data['username']}"
    assert data["address"]["city"] == "Gwenborough", f"Error: se esperaba validar ciudad Gwenborough y no figura en id 1 {data['id']}"