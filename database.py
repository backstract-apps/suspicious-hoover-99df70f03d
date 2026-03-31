

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-570fc2d253a74ac28e5b95fb1dda4a3c-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzQ5NDkyMTgsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ0MzM3LTlmMDEtN2Q3OC04ZjE0LTkzZGE5NDVkNGE1NSJdfSwicnciOnsibnMiOlsiMDE5ZDQzMzctOWYwMS03ZDc4LThmMTQtOTNkYTk0NWQ0YTU1Il19fSwicmlkIjoiNzRiZWRhYWEtYzNjNi00NTJjLWJmZWMtOGYwNjFiMjUyMDkxIn0.FYd1Ela9ZPYVGBRo-wKPSp6AbSsm-CGSSwo6op0jYgOWf3fiNtBCDePRbgwRiCX_xX8tVBxnOST19TjUfIO5Cg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

