from fastapi import FastAPI

# Initialize a FastAPI app instance
app = FastAPI()

# Mock database of crew members
crew = [
    {
        "id": 1,
        "name": "Cosmo",
        "role": "Captain"
    },
    {
        "id": 2,
        "name": "Alice",
        "role": "Engineer"
    },
    {
        "id": 3,
        "name": "Bob",
        "role": "Scientist"
    },
]

# Define the root endpoint with a GET method
@app.get("/")
def read_root():
    # Return simple JSON Response
    return {
        "message": "Welcome to the spaceship management system"
    }

# Define a new endpoint for retrieving crew members
@app.get("/crew_path/{crew_id}")
def read_crew_member_by_path(crew_id: int):
    for member in crew:
        if member["id"] == crew_id:
            return crew

    return {
        "message": "Crew member not found"
    }

@app.get("crew_query/member")
def read_crew_member_by_query(crew_id: int):
    for member in crew:
        if member["id"] == crew_id:
            return member

    return {
        "message": "Crew member not found"
    }