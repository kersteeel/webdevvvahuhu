from sqlmodel import SQLModel, Field

class Users(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    username: str
    password: str


class Tasks(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    userid: int
    task: str
    deadline: str


