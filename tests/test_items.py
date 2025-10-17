import os
import tempfile
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker


from app.main import app
from app.db.base import Base
from app.db.session import get_db


@pytest.fixture(scope="module")
def client():
# Use a temporary SQLite DB file per test module
    with tempfile.TemporaryDirectory() as tmpdir:
        test_db_url = f"sqlite:///{os.path.join(tmpdir, 'test.db')}"
        engine = create_engine(test_db_url, future=True)
        TestingSessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False, future=True)
        Base.metadata.create_all(bind=engine)


        def override_get_db():
            db = TestingSessionLocal()
            try:
                yield db
            finally:
                db.close()


        app.dependency_overrides[get_db] = override_get_db
        with TestClient(app) as c:
            yield c
        app.dependency_overrides.clear()




def test_crud_flow(client: TestClient):
    # Create
    r = client.post("/api/items/", json={"name": "apple", "description": "A red fruit"})
    assert r.status_code == 201, r.text
    created = r.json()
    assert created["name"] == "apple"


    # Get by id
    r = client.get(f"/api/items/{created['id']}")
    assert r.status_code == 200
    assert r.json()["name"] == "apple"


    # List
    r = client.get("/api/items/")
    assert r.status_code == 200
    data = r.json()
    assert isinstance(data, list) and len(data) == 1


    # Update
    r = client.put(f"/api/items/{created['id']}", json={"name": "banana", "description": "yellow"})
    assert r.status_code == 200
    assert r.json()["name"] == "banana"


    # Delete
    r = client.delete(f"/api/items/{created['id']}")
    assert r.status_code == 200
    assert r.json()["ok"] is True


    # Ensure gone
    r = client.get(f"/api/items/{created['id']}")
    assert r.status_code == 404