migrations is one of the most important concepts to master as a developer building applications 
i run into situations where i had to delete the entire applications database inorder to add new features but with proper setup and configruation 
i dont have to go through the entire process 
one ensure that the envy.py file has models imported and the target_metadata references the database file 
next the alembic.init file we have to ensure that sqlalchemy .url file points to our database 
finally when running the alembic revision --autogenerate -m 'message for the migration'
apply the migrations using the alembic upgrade head
