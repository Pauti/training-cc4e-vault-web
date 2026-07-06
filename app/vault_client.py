"""Thin HTTP client for the Vault API.

All communication with the upstream Vault happens through this module.
Keeps the FastAPI app free of httpx calls and makes the contract layer
testable in isolation.
"""

import os

import httpx

from .models import NewNote, Note

VAULT_API_URL = os.environ.get("VAULT_API_URL", "http://localhost:8001")


class VaultClient:
    """Synchronous client. Sufficient for the training; async upgrade is a future lab."""

    def __init__(self, base_url: str = VAULT_API_URL):
        self.base_url = base_url

    def list_notes(self) -> list[Note]:
        """Return every note in the Vault."""
        response = httpx.get(f"{self.base_url}/notes", timeout=5.0)
        response.raise_for_status()
        return [Note(**item) for item in response.json()]

    def write_note(self, note: NewNote) -> Note:
        """Create a new note in the Vault.

        Deliberately unimplemented in the stub. The Module 10 lab wires this up.
        """
        raise NotImplementedError(
            "Module 10 lab: implement POST to /notes on the Vault and return the created Note."
        )
