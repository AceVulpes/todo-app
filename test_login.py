def test_must_login_first(guest):
    r = guest.get("/")
    assert r.status_code == 302
    assert r.headers["Location"].endswith("/login")


def test_register_then_login(guest):
    guest.post("/register", data={"username": "kareem", "password": "1234"})
    guest.get("/logout")
    r = guest.post("/login", data={"username": "kareem", "password": "1234"})
    assert r.headers["Location"].endswith("/")
    assert b"Hi, kareem" in guest.get("/").data


def test_wrong_password(guest):
    guest.post("/register", data={"username": "kareem", "password": "1234"})
    guest.get("/logout")
    r = guest.post("/login", data={"username": "kareem", "password": "nope"})
    assert b"Wrong username or password" in r.data


def test_username_taken(guest):
    guest.post("/register", data={"username": "kareem", "password": "1234"})
    guest.get("/logout")
    r = guest.post("/register", data={"username": "kareem", "password": "5678"})
    assert b"already taken" in r.data


def test_password_not_saved_as_plain_text(guest):
    from app import load_users
    guest.post("/register", data={"username": "kareem", "password": "1234"})
    assert load_users()["kareem"] != "1234"