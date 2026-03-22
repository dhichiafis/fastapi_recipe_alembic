from fastapi import HTTPException,status,APIRouter,Depends
from models.model import *
from models.schemas import *
from database import *

from sqlalchemy.orm import Session 


post_router=APIRouter(tags=['posts'],prefix='/posts')


@post_router.post('/new',response_model=PostBase)
async def create_new_post(
    id:int,
    recipe_create:PostCreate,
    db:Session=Depends(connect)):
    recipe=db.query(Recipe).filter(Recipe.id==id).first()
    if not recipe:
        raise HTTPException(
            detail='recipe does not exist',
            status_code=400
        )
    post=Post(
        recipe_id=recipe.id,
        description=recipe_create.description,
    )
    db.add(post)
    db.commit()
    db.refresh(post)
    return post


@post_router.patch('/update')
async def update_post(id:int,db:Session=Depends(connect)):
    pass 


@post_router.get('/all',response_model=List[PostBase])
async def get_all_posts(db:Session=Depends(connect)):
    posts=db.query(Post).all()
    return posts

@post_router.get('/',response_model=PostBase)
async def get_recipe(id:int,db:Session=Depends(connect)):
    post=db.query(Post).filter(Post.id==id).first()
    return post 


@post_router.delete('/{id}',)
async def delete_post(id:int,db:Session=Depends(connect)):
    post=db.query(Post).filter(Post.id==id).first()
    if not post:
        raise HTTPException(
            detail='post does exist',
            status_code=400
        )
    db.delete(post)
    db.commit()
    return {'message':'post deleted'}
