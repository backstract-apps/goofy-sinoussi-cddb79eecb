

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-72d7d86c7e344ee2a18a3ef5592bd7ab-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzU2NTUzNzMsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ2ZDRlLWFjMDEtNzhmMy04YzdiLTZhMzQ2NGI4NzM2NSJdfSwicnciOnsibnMiOlsiMDE5ZDZkNGUtYWMwMS03OGYzLThjN2ItNmEzNDY0Yjg3MzY1Il19fSwicmlkIjoiNjk3OGIzOTEtNTA4ZS00ZmNkLTgxZWItMWY4NDRjNjg2NjMyIn0.Y5dKJXO3DPfVflFrpVR0OkODO9HIMdSdmlmkLsBmQ2_DHGMwpdEpcIeUF8FWqyfZwKKxM7Dt308s327bQKscAA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

