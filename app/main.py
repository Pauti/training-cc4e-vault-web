"""FastAPI app for the Vault web client.

Routes:
- GET /            → home page, list of notes + new-note form
- GET /notes       → HTMX partial: just the list of notes
- POST /notes      → (Module 10 lab): handle form submit, call Vault, swap list

The form on the home page is intentionally not wired in the stub.
"""

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from .vault_client import VaultClient

app = FastAPI(title="CC4E Vault Web")
templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")

vault = VaultClient()


@app.get("/", response_class=HTMLResponse)
def index(request: Request) -> HTMLResponse:
    """Render the home page."""
    notes = vault.list_notes()
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"notes": notes},
    )


@app.get("/notes", response_class=HTMLResponse)
def notes_partial(request: Request) -> HTMLResponse:
    """HTMX-target: re-render just the list of notes."""
    notes = vault.list_notes()
    return templates.TemplateResponse(
        request=request,
        name="partials/note_list.html",
        context={"notes": notes},
    )


# TODO (Module 10 lab): add POST /notes that:
# 1. Parses the form into a NewNote
# 2. Calls vault.write_note(note)
# 3. Returns the partials/note_list.html so HTMX can swap the list
