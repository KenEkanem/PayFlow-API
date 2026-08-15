from app.api.routes.health import health


def test_liveness():
    assert health() == {"status": "ok", "service": "payflow-api"}
