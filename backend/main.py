import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List

app = FastAPI()

class User(BaseModel):
    id: int
    name: str
    email: str
    password: str


class Users(BaseModel):
    users: List[User]


origins = [
    "http://localhost:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


momory_db: {'users': []}

@app.get('/users', response_model=User)
def get_users():
    return Users(users=momory_db['users'])

@app.post('/users', response_model=User)
def create_user(user: User):
    momory_db['users'].append(user)
    return user


if __name__ == '__main__':
    uvicorn.run(app, host='127.0.0.1', port=8000)