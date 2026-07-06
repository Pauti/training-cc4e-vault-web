"""API contract models for talking to the Vault.

These mirror the Vault's own models. If the Vault changes its API,
these must change too. That drift is exactly what BP-1 (Module 4) is about.
"""

from pydantic import BaseModel


class Note(BaseModel):
    """A note as returned by the Vault API."""

    slug: str
    title: str
    tags: list[str]
    body: str


class NewNote(BaseModel):
    """Payload for creating a new note via the Vault API."""

    title: str
    tags: list[str]
    body: str
    # TODO (Module 10 lab): add `source_url: str | None = None` here
    # AND on the Vault side, AND plumb it through templates and storage.
