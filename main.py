from fastapi import FastAPI
app = FastAPI()

# Define the root endpoint with a GET method
@app.get("/")
def read_root():
    # Return simple JSON Response
    return {
        "message": "Welcome to the spaceship management system"
    }