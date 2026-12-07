from app import app, add, subtract


def test_add():
    assert add(2, 3) == 5


def test_home():
    assert app.test_client().get("/").status_code == 200


def test_subtract():
    assert subtract(5, 3) == 2
