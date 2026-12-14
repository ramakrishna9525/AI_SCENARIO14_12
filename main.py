#object creation
from fastapi import FastAPI
app=FastAPI()
@app.post("/")
def post_example():
    return "POST example"
@app.get("/")
def get_example():
    return "Get example"
@app.put("/")
def put_example():
    return "Put example"
@app.delete("/")
def delete_example():
    return "Delete example"
@app.patch("/")
def path_example():
    return "Patch example"
