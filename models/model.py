from sqlalchemy import Column,Integer,String,Boolean,DateTime,ForeignKey
from datetime import datetime
from sqlalchemy.orm import relationship
from database import *


class Recipe(Base):
    __tablename__='recipes'
    id=Column('id',Integer,primary_key=True)
    title=Column('title',String)
    description=Column('description',String, nullable=True)
    image=Column('image',String,nullable=True)
    created_at=Column('created_at',DateTime,default=datetime.now)
    posts=relationship('Post',back_populates='recipe')

class Post(Base):
    __tablename__='posts'
    id=Column('id',Integer,primary_key=True)
    description=Column('description',String,nullable=True)
    recipe_id=Column('recipe_id',Integer,ForeignKey('recipes.id'),nullable=True)
    created_at=Column('created_at',DateTime,default=datetime.now)
    recipe=relationship('Recipe',back_populates='posts')