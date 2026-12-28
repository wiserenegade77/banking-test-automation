import secrets
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from app.db import connect, seed


@asynccontextmanager
async def lifespan(app):
    seed()
    yield


app = FastAPI(title="Mock Bank", lifespan=lifespan)
TOKENS = {}


class Login(BaseModel):
    username: str
    pin: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/login")
def login(body: Login):
    with connect() as con:
        row = con.execute(
            "SELECT id FROM members WHERE username = ? AND pin = ?",
            (body.username, body.pin),
        ).fetchone()
        if row is None:
            raise HTTPException(status_code=401, detail="wrong username or PIN")
        token = secrets.token_hex(16)
        TOKENS[token] = row["id"]
        return {"token": token}
