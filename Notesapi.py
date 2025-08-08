from fastapi import FastAPI
from typing import Optional
from pydantic import BaseModel

app=FastAPI()

Note={}

class notes(BaseModel):

    note_name :  str 
    content  : str
    key_word :  Optional[str] = None
    tags : Optional[list[str]]= None

class upnote(BaseModel):
    note_name : Optional[str]= None 
    content  :  Optional[str] = None
    key_word :  Optional[str] = None
    tags : Optional[list[str]]= None  

@app.post("/Note/{note_id}")
def crete_note(note_id: int , note :  notes ):
    if note_id in Note:
        return {" note already exists "}
    Note[note_id]= note
    return Note[note_id]

@app.get("/Note/{note_id}")
def search_note(note_id : int):
    if note_id not in Note:
        return {"Error: Note not present"}
    return Note[note_id]
  
@app.get("/get_all")
def get_all_notes():
    return Note

@app.put("/Note/{note_id}")
def update(note_id: int , up:upnote):
    if note_id not in Note:
        return {"Note doesnt exist"}
    Note[note_id]= up
    return Note[note_id]

@app.delete("/Note/{note_id}")
def delete(note_id: int):
    if note_id not in Note:
        return{'notes not present '}
    del Note[note_id]
    return {"note deleted "}

@app.get("/key")
def get(keyword : str):
    results={}
    for id,note in Note.items():
        if keyword.lower() in note.note_name.lower() or keyword.lower() in note.content.lower():
            results[id] = note 
    return results 

@app.get("/tags")
def tag(tag:str):
    results={}
    for id,note in Note.items():
        if tag  in note.tags:
            results[id]=note
    return results 
