

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-a6102e87dae34fb5b71bfb2fb5020c8b-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzQ2MDIyMjUsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQyZTg4LWU3MDEtNzdhYS04NDJlLWJiZmI4OTIxZWUxOCJdfSwicnciOnsibnMiOlsiMDE5ZDJlODgtZTcwMS03N2FhLTg0MmUtYmJmYjg5MjFlZTE4Il19fSwicmlkIjoiYTAyNGJmNGQtM2RjNi00YjU0LWIxNTEtNWFiYjM1NWFiY2ZiIn0.Ta3Tio8wzomvRTpneZtU-6uoK-UZM3VKc2s9k8clgP3z7o5Hjzlg9-xIGYvTQnZrCtiwwnZhuG7MgVAtXH1KCA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

