
from app.database.connection import engine, Base

# Import all models so SQLAlchemy registers them
from app.models import (
    User,
    Repository,
    PullRequest,
    ReviewSession,
    AgentExecution,
    Finding,
    Feedback,
)

try:
    print("Connecting to PostgreSQL...")

    with engine.connect() as connection:
        print("PostgreSQL connection successful!")

    print("\nRegistered SQLAlchemy models:")

    for table_name in Base.metadata.tables:
        print(f" - {table_name}")

    print("\nTotal models:", len(Base.metadata.tables))

except Exception as error:
    print("Verification failed!")
    print(error)

