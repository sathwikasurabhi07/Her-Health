
from app.database import Base, engine
from app import models

# Create all tables defined in the models
Base.metadata.create_all(bind=engine)

print("Database and tables created successfully!")
print("Tables:", list(Base.metadata.tables.keys()))
