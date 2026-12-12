from unittest.mock import patch

from fastapi.testclient import TestClient
from inference_router import ComputeClass, InferenceProfile
from main import app, router


def test_blank_memories_do_not_inflate_empty_context():
    profile = InferenceProfile(ComputeClass.UNAVAILABLE, "", "fake", 0, "passthrough")
    with patch.object(router, "probe", return_value=profile), TestClient(app) as client:
        response = client.post(
            "/compress",
            json={
                "prompt": "test",
                "session_history": "  \n",
                "lance_results": " \t\n",
            },
        )

    assert response.status_code == 200
    data = response.json()
    assert data["compressed_context"] == ""
    assert data["original_chars"] == data["compressed_chars"] == 0
    assert data["reduction_pct"] == 0.0
