from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to LPU Events Calendar"}

@app.post("/login")
def login():
    return {"message": "Login successful"}

@app.post("/register")
def register():
    return {"message": "User registered"}

@app.get("/events")
def get_events():
    return {"message": "All events"}

@app.get("/events/{id}")
def get_event(id: int):
    return {"message": f"Event {id}"}

@app.post("/events")
def add_event():
    return {"message": "Event added"}

@app.put("/events/{id}")
def update_event(id: int):
    return {"message": f"Event {id} updated"}

@app.delete("/events/{id}")
def delete_event(id: int):
    return {"message": f"Event {id} deleted"}

@app.get("/search")
def search():
    return {"message": "Search event"}

@app.post("/interest/{event_id}")
def interest(event_id: int):
    return {"message": f"Interested in event {event_id}"}