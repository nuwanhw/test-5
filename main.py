from fastapi import FastAPI, HTTPException, Body
from fastapi.responses import JSONResponse
from pymongo import MongoClient
from bson import ObjectId
from typing import Any, Dict, List
import os
import uvicorn


# MongoDB configuration (hardcoded as per requirements)
MONGODB_URI = "mongodb+srv://nuwanwp:zXi15ByhNUNFEOOD@cluster0.gjas8wj.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"
MONGODB_DB = "fastapi_mongo_api"


app = FastAPI(title="FastAPIMongoAPI")


# Initialize MongoDB client and database
client = MongoClient(MONGODB_URI)
db = client[MONGODB_DB]


def serialize_document(document: Dict[str, Any]) -> Dict[str, Any]:
    """Convert MongoDB document's ObjectId to string for JSON serialization."""
    if document is None:
        return document
    serialized = dict(document)
    if "_id" in serialized and isinstance(serialized["_id"], ObjectId):
        serialized["_id"] = str(serialized["_id"])
    return serialized


@app.get("/{entity}")
def get_all(entity: str) -> JSONResponse:
    collection = db[entity]
    documents: List[Dict[str, Any]] = list(collection.find())
    serialized_docs = [serialize_document(doc) for doc in documents]
    return JSONResponse(content=serialized_docs)


@app.get("/{entity}/{item_id}")
def get_by_id(entity: str, item_id: str) -> JSONResponse:
    try:
        object_id = ObjectId(item_id)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid ObjectId format")

    collection = db[entity]
    document = collection.find_one({"_id": object_id})
    if not document:
        raise HTTPException(status_code=404, detail="Document not found")
    return JSONResponse(content=serialize_document(document))


@app.post("/{entity}")
def save_new(entity: str, payload: Dict[str, Any] = Body(...)) -> JSONResponse:
    collection = db[entity]
    insert_result = collection.insert_one(payload)
    inserted = collection.find_one({"_id": insert_result.inserted_id})
    return JSONResponse(content=serialize_document(inserted))


@app.put("/{entity}/{item_id}")
def update_by_id(entity: str, item_id: str, payload: Dict[str, Any] = Body(...)) -> JSONResponse:
    try:
        object_id = ObjectId(item_id)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid ObjectId format")

    if not isinstance(payload, dict) or len(payload) == 0:
        raise HTTPException(status_code=400, detail="Request body must be a non-empty JSON object")

    collection = db[entity]
    update_result = collection.update_one({"_id": object_id}, {"$set": payload})
    if update_result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Document not found")

    updated = collection.find_one({"_id": object_id})
    return JSONResponse(content=serialize_document(updated))


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run("main:app", host="0.0.0.0", port=port)


