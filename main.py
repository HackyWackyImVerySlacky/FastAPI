from fastapi import FastAPI



app = FastAPI()



@app.get ("/api")
def api_root():
    return {"message": "Hello, everyone!"}
