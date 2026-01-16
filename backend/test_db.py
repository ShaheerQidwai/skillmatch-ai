from db import SessionLocal
from models import Resume

db = SessionLocal()
resume = Resume(filename="test.pdf", filepath="uploads/test.pdf", user_id=1)
db.add(resume)
db.commit()
db.refresh(resume)
print("Inserted Resume ID:", resume.id)
db.close()


# from db import SessionLocal
# from models import User

# db = SessionLocal()

# # Create a test user
# user = User(email="test@example.com", password="password123")
# db.add(user)
# db.commit()
# db.refresh(user)

# print("Inserted User ID:", user.id)

# db.close()
