"""Route smoke tests. The Vault is mocked at the client level."""

from unittest.mock import patch

from fastapi.testclient import TestClient

from app.main import app
from app.models import Note

client = TestClient(app)


@patch("app.main.vault.list_notes")
def test_index_renders_with_notes(mock_list: object) -> None:
    """The home page renders with a list of notes from the Vault."""
    mock_list.return_value = [
        Note(slug="hello", title="Hello", tags=["test"], body="hi"),
    ]
    response = client.get("/")
    assert response.status_code == 200
    assert "Hello" in response.text
    assert "test" in response.text


@patch("app.main.vault.list_notes")
def test_notes_partial_returns_just_the_list(mock_list: object) -> None:
    """The HTMX endpoint returns the partial, not the full page."""
    mock_list.return_value = []
    response = client.get("/notes")
    assert response.status_code == 200
    # Partials do not include the <html> shell.
    assert "<html" not in response.text


# TODO (Module 10 lab): add test_post_notes_creates_via_vault here.
