from db import SessionLocal
from models import User

db = SessionLocal()

user = User(
    email="test@example.com",
    password="test123"
)

db.add(user)
db.commit()
db.refresh(user)

print("User ID:", user.id)
