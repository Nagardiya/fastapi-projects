#CORS browser ka rule hai jo batata hai ki ek website dusri website ke server se data le sakti hai ya nahi


from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # abhi sab allow (learning ke liye)
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/data")
async def get_data():
    return {"msg": "Hello from FastAPI Backend"}

