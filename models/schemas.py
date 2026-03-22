from pydantic import BaseModel,ConfigDict
from typing import List,Optional
from datetime import datetime



class PostCreate(BaseModel):
    description:Optional[str]=None


class PostBase(PostCreate):
    id:int 
    recipe_id:int 
    created_at:datetime


class RecipeCreate(BaseModel):
    title:str=None 
    image:Optional[str]=None 
    description:Optional[str]=None 
    


class RecipeUpdate(BaseModel):
    pass 


class RecipeBase(RecipeCreate):
    id:int 
    created_at:datetime=None
    posts:Optional[List[PostBase]]    
    model_config=ConfigDict(from_attributes=True)


