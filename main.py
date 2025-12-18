from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import SQLModel, Session, create_engine, select

from models import Users, Tasks

app = FastAPI()

# ✅ CORS (REQUIRED)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Database
engine = create_engine("sqlite:///database.db", echo=True)
SQLModel.metadata.create_all(engine)

# ================= USERS =================

@app.post("/Users/", summary="Register user")
def create_user(user: Users):
    with Session(engine) as session:
        session.add(user)
        session.commit()
        session.refresh(user)
        return user

@app.post("/Users/login", summary="Login user")
def login(user: Users):
    with Session(engine) as session:
        statement = select(Users).where(
            (Users.username == user.username) &
            (Users.password == user.password)
        )
        result = session.exec(statement).first()

        if result:
            return result.id
        return False

# ================= TASKS =================

@app.post("/Tasks/", summary="Create task")
def create_task(task: Tasks):
    with Session(engine) as session:
        session.add(task)
        session.commit()
        session.refresh(task)
        return task

@app.get("/Tasks/{user_id}", summary="Get tasks by user")
def get_tasks(user_id: int):
    with Session(engine) as session:
        statement = select(Tasks).where(Tasks.userid == user_id)
        tasks = session.exec(statement).all()

        if not tasks:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="No tasks found"
            )
        return tasks
