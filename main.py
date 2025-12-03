from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"status": "IoT Web Service is running"}

@app.get("/temperature")
def read_temp():
    # пока данные фейковые
    import random
    return {"temperature": random.uniform(20, 30)}
