

#User form fill karta hai – jaise login me username/password.

#orm submit karta hai – browser ek POST request banata hai aur data (username/password) API ko bhejta hai.

#API (FastAPI) ye data receive karta hai aur check karta hai – jaise password sahi hai ya nahi.

#API response bhejta hai – browser ko: “Login successful” ya “Wrong password”

from typing import Annotated

from fastapi import FastAPI, Form

app = FastAPI()


@app.post("/login/")
async def login(username: Annotated[str, Form()], password: Annotated[str, Form()]):
    return {"username": username}