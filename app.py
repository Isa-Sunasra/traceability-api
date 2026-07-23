def login(username: str, password: str, users: dict) -> dict:
    """Authenticate a user; returns {'ok': bool, 'token': str|None}."""
    if username in users and users[username] == password:
        return {"ok": True, "token": f"tok-{username}"}
    return {"ok": False, "token": None}
