from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# 1. Database URL 
# If running locally: localhost. If in Docker: use the service name (e.g., 'db')
SQLALCHEMY_DATABASE_URL = "postgresql://postgres:dayyeh123@db_books:5432/library_db"

# 2. Create Engine
engine = create_engine(SQLALCHEMY_DATABASE_URL)

# 3. Create SessionLocal (the factory for DB sessions)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 4. Base class for your Models
Base = declarative_base()

# 5. The get_db generator
def get_db():
   
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()