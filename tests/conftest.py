import os

TEST_DATABASE_URL = os.getenv(
    "TEST_DATABASE_URL",
    "postgresql+psycopg://payflow:payflow@localhost:5432/payflow_test",
)
os.environ["DATABASE_URL"] = TEST_DATABASE_URL
os.environ["JWT_SECRET"] = "test-secret-at-least-16-characters"

import pytest
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker

from app.db.session import Base, get_db
from app.main import app

admin_url = TEST_DATABASE_URL.rsplit("/", 1)[0] + "/postgres"
admin_engine = create_engine(admin_url, isolation_level="AUTOCOMMIT")
with admin_engine.connect() as connection:
    exists = connection.scalar(
        text("SELECT 1 FROM pg_database WHERE datname = 'payflow_test'")
    )
    if not exists:
        connection.execute(text("CREATE DATABASE payflow_test"))
admin_engine.dispose()

engine = create_engine(TEST_DATABASE_URL, pool_pre_ping=True)
TestingSession = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)


@pytest.fixture(autouse=True)
def database():
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    yield
    Base.metadata.drop_all(engine)


@pytest.fixture
def db():
    with TestingSession() as session:
        yield session


def override_db():
    with TestingSession() as session:
        yield session


app.dependency_overrides[get_db] = override_db
