Notes API (FastAPI)

A simple Notes Management API built with **FastAPI**.  
Supports create, read, update, delete, search, and filter notes.

How to Run
pip install fastapi uvicorn pydantic
uvicorn main:app --reload

Open: http://127.0.0.1:8000/docs

Endpoints
POST /Note/{note_id} → Create note  
GET /Note/{note_id} → Get note by ID  
GET /get_all → Get all notes  
PUT /Note/{note_id} → Update note  
DELETE /Note/{note_id} → Delete note  
GET /key?keyword= → Search by keyword  
GET /tags?tag=→ Filter by tag  

Example
{
  "note_name": "Shopping List",
  "content": "Buy milk and bread",
  "key_word": "grocery",
  "tags": ["shopping", "grocery"]
}
