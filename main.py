from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message" : "hello how are you"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/version")
def version():
    return {"version": app.version}
