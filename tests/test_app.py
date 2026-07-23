from app import login


def test_login_success():
    result = login("alice", "s3cret", {"alice": "s3cret"})
    assert result == {"ok": True, "token": "tok-alice"}


def test_login_failure():
    result = login("alice", "wrong", {"alice": "s3cret"})
    assert result == {"ok": False, "token": None}
