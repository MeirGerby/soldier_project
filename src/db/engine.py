from sqlmodel import Field, SQLModel, create_engine 
from datetime import datetime, timezone



class Agent(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str 
    roll: str

class Terrorist(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True) 
    name: str 


class Reports(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    agent_id: int | None = Field(default=None, foreign_key="agent.id")
    terrorist_id: int | None = Field(default=None, foreign_key="terrorist.id")
    dt: datetime = Field(default_factory=lambda:datetime.now(timezone.utc))
    information: str 



sqlite_file_name = "data\\table.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"

def engine():
    return create_engine(sqlite_url, echo=True)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine())


if __name__ == "__main__":
    create_db_and_tables()







