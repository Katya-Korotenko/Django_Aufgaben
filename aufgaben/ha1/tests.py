from django.test import TestCase
import pytest


@pytest.mark.parametrize("name", ["Anna", "Ivan", "Maria", "Alex"])
@pytest.mark.django_db
def test_hello_view(client, name):
    response = client.get(f'/hello/{name}/')
    assert response.status_code == 200
    assert response.content.decode() == f'Hello, {name}!'