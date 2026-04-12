import requests


def test_get_posts():

    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts"
    )

    assert response.status_code == 200

    json_data = response.json()

    assert len(json_data) > 0