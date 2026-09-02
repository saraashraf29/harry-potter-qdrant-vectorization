from fastapi.testclient import TestClient
from Backend.app.main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_query_missing_field():
    # اختبار إرسال طلب بدون الحقل المطلوب (query)
    response = client.post("/query", json={"wrong_field": "Hello"})
    assert response.status_code == 422 # error in inputs