from fastapi import FastAPI
app = FastAPI()


@app.get("/")
def home():
    return {"message": "FastAPI is working"}

@app.get("/add")
def add(a:int,b:int):
    return{"Result":a+b} 

@app.get("/health")
def health_check():
    return {"status": "healthy"}