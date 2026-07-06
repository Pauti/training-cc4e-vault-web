"""Tests for the vault client. The Vault HTTP layer is mocked via respx."""

import httpx
import pytest

from app.models import NewNote
from app.vault_client import VaultClient


def test_list_notes_parses_response(monkeypatch: pytest.MonkeyPatch) -> None:
    """Returns Note models from the vault's /notes endpoint."""

    def fake_get(url: str, timeout: float) -> httpx.Response:
        assert url.endswith("/notes")
        return httpx.Response(
            200,
            json=[
                {"slug": "hello", "title": "Hello", "tags": ["a", "b"], "body": "x"},
            ],
            request=httpx.Request("GET", url),
        )

    monkeypatch.setattr("app.vault_client.httpx.get", fake_get)
    client = VaultClient(base_url="http://test")
    notes = client.list_notes()
    assert len(notes) == 1
    assert notes[0].slug == "hello"


def test_write_note_is_unimplemented() -> None:
    """The stub deliberately raises until the lab wires the POST."""
    client = VaultClient()
    with pytest.raises(NotImplementedError):
        client.write_note(NewNote(title="x", tags=[], body="y"))
