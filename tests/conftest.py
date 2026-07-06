from __future__ import annotations

import sqlite3
from typing import Iterator

import pytest
from fastapi.testclient import TestClient

from app.api.routes import get_connection
from app.database import connect, reset_database
from app.main import app


@pytest.fixture()
def conn() -> Iterator[sqlite3.Connection]:
    connection = connect(db_path=None)
    reset_database(connection)
    try:
        yield connection
    finally:
        connection.close()


@pytest.fixture()
def client(conn: sqlite3.Connection) -> Iterator[TestClient]:
    def override_connection() -> Iterator[sqlite3.Connection]:
        yield conn

    app.dependency_overrides[get_connection] = override_connection
    try:
        yield TestClient(app)
    finally:
        app.dependency_overrides.clear()
