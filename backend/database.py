import os

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# O endereço do banco vem da variável DATABASE_URL (os testes e o Docker usam isso);
# sem ela, continua o SQLite local de sempre.
SQLALCHEMY_DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./library.db")

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()
