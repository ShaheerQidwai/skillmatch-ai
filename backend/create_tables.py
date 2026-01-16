from db import engine, Base
from models import User, Resume

Base.metadata.create_all(bind=engine)

print("Tables created successfully")
