from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

# TEST A: GET /health
def test_get_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

# TEST B: POST /chat with an empty question
def test_post_chat():
    response = client.post("/chat", json = {"question":""})

    assert response.status_code == 422
    
# FAKE: a function shaped like ask_llm, always returning the same 5 keys
def fake_llm_success(question: str, temperature :float = 0.0):
    return {"answer": "Cold fake answer", "confidence": 0.9, "needs_human": False, "tokens": 10, "error": None}

# TEST C: POST/ chat with a valid question, using the fake
def test_fake_ask_llm(monkeypatch):
    monkeypatch.setattr("app.main.ask_llm", fake_llm_success)
    response = client.post("/chat", json={"question": "where is my order?"})

    assert response.status_code == 200
    assert response.json()["answer"] == "Cold fake answer"

# app.main instead of app.llm_client because main function is tested via api(fastapi) no the function by itself directly since main file holds enroute via app