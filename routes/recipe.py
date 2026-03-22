from fastapi import HTTPException,status,APIRouter,Depends
from models.model import *
from models.schemas import *
from database import *

from sqlalchemy.orm import Session 


recipe_router=APIRouter(tags=['recipes'],prefix='/recipes')


@recipe_router.post('/new',response_model=RecipeBase)
async def create_new_recipe(
    recipe_create:RecipeCreate,
    db:Session=Depends(connect)):
    recipe=Recipe(
        title=recipe_create.title,
       # image=recipe_create.image,
        description=recipe_create.description,
    )
    db.add(recipe)
    db.commit()
    db.refresh(recipe)
    return recipe


@recipe_router.patch('/update')
async def update_recipe(id:int,db:Session=Depends(connect)):
    pass 


@recipe_router.get('/all',response_model=List[RecipeBase])
async def get_all_recipe(db:Session=Depends(connect)):
    recipes=db.query(Recipe).all()
    return recipes

@recipe_router.get('/',response_model=RecipeBase)
async def get_recipe(id:int,db:Session=Depends(connect)):
    recipe=db.query(Recipe).filter(Recipe.id==id).first()
    return recipe  


@recipe_router.delete('/{id}',)
async def delete_recipe(id:int,db:Session=Depends(connect)):
    recipe=db.query(Recipe).filter(Recipe.id==id).first()
    if not recipe:
        raise HTTPException(
            detail='recipe does exist',
            status_code=400
        )
    db.delete(recipe)
    db.commit()
    return {'message':'recipe deleted'}
