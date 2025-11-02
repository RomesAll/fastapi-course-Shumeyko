from fastapi import FastAPI
from pydantic import BaseModel, ConfigDict, EmailStr, Field
import uvicorn

class UserSchemas(BaseModel):
    id: int
    name: str
    email: EmailStr

class UserSchemasAdditionalInf(UserSchemas):
    city: str
    old: int = Field(ge=1, le=100)

app = FastAPI()

users = []

@app.get('/users')
def get_users():
    return {'message': users}

@app.post('/users/create')
def create_users(user: UserSchemas):
    users.append(user)
    return {'message': 'ok'}

if __name__ == '__main__':
    uvicorn.run("main:app", reload=True)