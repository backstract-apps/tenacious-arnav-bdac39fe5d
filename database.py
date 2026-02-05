

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-e2cdd1de19c84d9994efa137d3ff77b7-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzAyNzMxNTIsInAiOnsicm9hIjp7Im5zIjpbIjRhODY1ZmY1LTlkMWUtNGExNi05OTk5LWQ5MjU2ZTdiZmY2NyJdfSwicnciOnsibnMiOlsiNGE4NjVmZjUtOWQxZS00YTE2LTk5OTktZDkyNTZlN2JmZjY3Il19fSwicmlkIjoiZTBiYThiMDUtNTIxMC00Y2NhLWFmZDgtY2UwNDVhMmQ1ZDFhIn0.Rh2b23ZcfmHH7C-U_n4_Jg152-Wn4tKieaxIrwgo4vChyQTy7xfGlKSxphf4FwoDa-5cMxiKL784rluwtNupDw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

