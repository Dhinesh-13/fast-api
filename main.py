from typing import Optional
from fastapi import FastAPI, Header
from pydantic import BaseModel

app= FastAPI()

# '/hello'
@app.get('/')
async def read_root():
    return {"messsage" : "Hello gopal"}


# querry paramater
@app.get('/geet')
async def root_ref(name:str)->dict:
    return {"massage" : f"hello {name}"}

# optional query parameter

@app.get('/geer')
async def optional_parms(name : Optional[str] = "User", age: int= 0)-> dict:
	return {"massage" : f"Name {name}" , "age" : age} 

class User(BaseModel):
     name : str
     age : int 
     salary : float

@app.post('/create_user')
async def crete_user(user : User)->dict:
     return {
            "name" : user.name,
            "age" : user.age,
            "salary" : user.salary
     }
@app.get('/get_header')
async def read_heaader(
	accept : str = Header(None),
	content_type : str = Header(None)
):

	request_header = {}
	request_header['Accept']= accept
	request_header['Content_type']= content_type
	return request_header