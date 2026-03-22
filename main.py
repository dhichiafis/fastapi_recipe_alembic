from fastapi import FastAPI,Depends
import uvicorn 
from routes.recipe import recipe_router
from routes.posts import post_router
from database import *


#Base.metadata.create_all(bind=engine)
app=FastAPI()
app.include_router(recipe_router)
app.include_router(post_router)

@app.get('/')
async def home():
    return {
        'message':'getting to the home of alambic'
    }