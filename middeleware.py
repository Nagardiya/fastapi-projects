
#👉 Middleware ek function hota hai jo har request ke pehle aur har response ke baad chalta hai,
#aur call_next request ko API tak bhejne ka kaam karta hai
#👉 Middleware yahan laga hai:

#@app.middleware("http")
# #👉 Is middleware ka kaam hai:
#Har request ka processing time nikalna
#Aur response ke header me add kar dena

import time
from fastapi import FastAPI, Request

app = FastAPI()

# ✅ Middleware
@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    start_time = time.perf_counter()
    response = await call_next(request)
    process_time = time.perf_counter() - start_time
    response.headers["X-Process-Time"] = str(process_time)
    return response

# ✅ AT LEAST ONE ROUTE (VERY IMPORTANT)
@app.get("/")
async def home():
    return {"message": "Hello FastAPI"}
