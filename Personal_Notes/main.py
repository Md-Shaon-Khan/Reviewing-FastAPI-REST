# from fastapi import FastAPI
# from pydantic import BaseModel

# app = FastAPI()

# notes = []

# class Note(BaseModel):
#     title:str
#     content: str

# @app.get("/")
# def home():
#     return {"message": "Welcome to FastAPI!"}

# @app.post("/notes")
# def create_notes(note: Note):

#     new_note = {
#         "id": len(notes) + 1,
#         "title": note.title,
#         "content": note.content
#     }

#     notes.append(new_note)

#     return {
#         "message": "Note created successfully",
#         "note": new_note
#     }

# @app.get("/notes")
# def get_notes():
#     return {
#         "total_notes": len(notes),
#         "notes": notes
#     }

# @app.get("/notes/{note_id}")
# def get_single_note(note_id: int):

#     for note in notes:
#         if note["id"] == note_id:
#             return note

#     return {"message": "Note not found"}


# # DELETE a note by ID
# @app.delete("/notes/{note_id}")
# def delete_note(note_id: int):

#     for note in notes:
#         if note["id"] == note_id:

#             notes.remove(note)

#             return {
#                 "message": "Note deleted successfully"
#             }

#     return {"message": "Note not found"}



from fastapi import FastAPI
from fastapi import Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

app = FastAPI()

# Serve CSS and other static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# HTML templates
templates = Jinja2Templates(directory="templates")

# Temporary storage
notes = []

# Note data structure
class Note(BaseModel):
    title: str
    content: str


# Home page
@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {"request": request}
    )


# Create note
@app.post("/notes")
def create_note(note: Note):
    new_note = {
        "id": len(notes) + 1,
        "title": note.title,
        "content": note.content
    }

    notes.append(new_note)

    return new_note


# Get all notes
@app.get("/notes")
def get_notes():
    return {
        "total_notes": len(notes),
        "notes": notes
    }


# Get single note
@app.get("/notes/{note_id}")
def get_single_note(note_id: int):
    for note in notes:
        if note["id"] == note_id:
            return note

    return {"message": "Note not found"}


# Delete note
@app.delete("/notes/{note_id}")
def delete_note(note_id: int):
    for note in notes:
        if note["id"] == note_id:
            notes.remove(note)
            return {"message": "Note deleted successfully"}

    return {"message": "Note not found"}
