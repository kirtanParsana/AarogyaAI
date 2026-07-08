from backend.database.db import engine
from backend.database.models import Base


def initialize_database():

    # Create all tables from ORM models
    Base.metadata.create_all(bind=engine)

    print("Database tables created successfully.")


if __name__ == "__main__":
    initialize_database()