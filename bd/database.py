import os
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

databaseUrl = os.getenv("DATABASE_URL")

if databaseUrl:
    # Render a veces entrega postgres:// y SQLAlchemy prefiere postgresql://
    if databaseUrl.startswith("postgres://"):
        databaseUrl = databaseUrl.replace("postgres://", "postgresql://", 1)
    engine = create_engine(databaseUrl, echo=True)
else:
    sqliteName = "movies.sqlite"
    base_dir = os.path.dirname(os.path.realpath(__file__))
    databaseUrl = f"sqlite:///{os.path.join(base_dir, sqliteName)}"
    engine = create_engine(
        databaseUrl, echo=True, connect_args={"check_same_thread": False}
    )

Session = sessionmaker(bind=engine)
Base = declarative_base()