from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

# Initialize FastAPI app
app = FastAPI(title="REST API", description="A REST API built with FastAPI")

# Pydantic model for request/response validation
class Item(BaseModel):
    id: Optional[int] = None
    name: str
    description: Optional[str] = None
    price: float
    available: bool = True

# In-memory storage (replace with a database for production)
items_db: List[Item] = [
    Item(id=1, name="Sample Item", description="A sample item", price=9.99, available=True)
]

# Health check endpoint
@app.get("/health")
def health_check():
    return {"status": "API is running"}

# TODO: Implement CRUD endpoints below

# GET /items - Retrieve all items
# POST /items - Create a new item
# GET /items/{id} - Retrieve a specific item
# PUT /items/{id} - Update an item
# DELETE /items/{id} - Delete an item
