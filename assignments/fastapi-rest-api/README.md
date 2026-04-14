# 📘 Assignment: FastAPI REST API

## 🎯 Objective

Develop a comprehensive REST API using FastAPI that demonstrates core concepts including routing, request validation, error handling, and data persistence. Students will build a functional backend service that can handle multiple endpoints and various HTTP operations.

## 📝 Tasks

### 🛠️ Set Up FastAPI Project Environment

#### Description
Initialize and configure a FastAPI project with all necessary dependencies. Create the basic project structure with a main application file and ensure the development server can run successfully.

#### Requirements
Completed project should:

- Install FastAPI and Uvicorn using pip or requirements.txt
- Create a main application file (e.g., `main.py`) with FastAPI initialized
- Configure and run the development server on localhost:8000
- Include a health check endpoint (`GET /health`) that returns a status message

### 🛠️ Create CRUD Endpoints for a Resource

#### Description
Implement a complete set of CRUD (Create, Read, Update, Delete) operations for a resource of your choice (e.g., tasks, books, users). Use appropriate HTTP methods (GET, POST, PUT, DELETE) and implement proper routing.

#### Requirements
Completed API should:

- Create a POST endpoint (`/items` or `/resources`) to add new items
- Create a GET endpoint to retrieve all items (`/items`)
- Create a GET endpoint with path parameter to retrieve a specific item (`/items/{id}`)
- Create a PUT endpoint to update an existing item (`/items/{id}`)
- Create a DELETE endpoint to remove an item (`/items/{id}`)

### 🛠️ Implement Request Validation and Error Handling

#### Description
Add Pydantic models for request validation and implement comprehensive error handling to ensure data integrity and provide meaningful feedback to API consumers.

#### Requirements
Completed API should:

- Define Pydantic models for request and response data structures
- Validate input data automatically when receiving requests
- Return appropriate HTTP status codes (200, 201, 400, 404, 500)
- Provide error messages with meaningful descriptions when validation fails
- Handle edge cases such as duplicate IDs or attempting to delete non-existent items
