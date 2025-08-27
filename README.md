FastAPIMongoAPI

A minimal FastAPI REST API backed by MongoDB Atlas. Collections are dynamic based on the `{entity}` path segment. Requests accept any JSON object and documents are stored as-is. MongoDB ObjectIds are serialized to strings in responses.

Endpoints
- `GET /{entity}`: Fetch all documents in a collection
- `GET /{entity}/{item_id}`: Fetch one document by ObjectId
- `POST /{entity}`: Save a new document (JSON body stored as-is)
- `PUT /{entity}/{item_id}`: Update fields of a document by ObjectId

Local Development

Prerequisites
- Python 3.9+

Install dependencies
```bash
pip install -r requirements.txt
```

Run the API
```bash
python main.py
```

Server will start on `http://localhost:8000`.

Deployment on Render
1. Push this code to your GitHub repo named `test-3`.
2. In Render, create a new Web Service and connect the `test-3` repository.
3. Use the following Start Command:
```bash
uvicorn main:app --host 0.0.0.0 --port $PORT
```
4. Leave other settings default or adjust as needed. Render will build and run the service.

Notes
- MongoDB Atlas URI and database name are hardcoded in `main.py` as required.
- Documents are returned with `_id` converted to string for JSON compatibility.

