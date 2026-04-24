

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-96815326eb6a44229edadfa2a8354026-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzcwMjYxNTAsInAiOnsicm9hIjp7Im5zIjpbIjAxOWRiZjAzLTI2MDEtN2U0MS04YzY3LWVjYTc5NGE1MThkNSJdfSwicnciOnsibnMiOlsiMDE5ZGJmMDMtMjYwMS03ZTQxLThjNjctZWNhNzk0YTUxOGQ1Il19fSwicmlkIjoiODY3NzdlMmEtNjdkMC00NGNmLThjZmQtOTM4N2Y5YzYyMmQxIn0.nOmKZ_mz8lqH1RRQILGJm7apFMaEjgFIjHvqvoAF0222M-dfLVJYLA14A1jIeyEMfcX-k3gJLYUU0vCSVtbEBg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

