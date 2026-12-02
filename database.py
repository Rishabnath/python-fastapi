from sqlalchemy import URL, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

db_url = URL.create(
    drivername="postgresql+psycopg2",
    username="postgres",
    password="Rishab@2003",
    host="localhost",
    port=5432,
    database="python_project",
)

engine = create_engine(db_url)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()