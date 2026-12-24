from fastapi import FastAPI, status
from pydantic import BaseModel, ConfigDict, Field, field_validator


class TaskCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    titulo: str = Field(min_length=1)

    @field_validator("titulo")
    @classmethod
    def clean_title(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("El título no puede estar vacío")
        return cleaned


class Task(TaskCreate):
    id: int


def create_app() -> FastAPI:
    tasks: list[Task] = []
    next_id = 1

    app = FastAPI(
        title="Cue Codigo2 Mini",
        version="0.1.0",
        docs_url=None,
        redoc_url=None,
        openapi_url=None,
    )

    @app.get("/health")
    def health() -> dict[str, str]:
        return {"status": "ok"}

    @app.get("/tareas", response_model=list[Task])
    def list_tasks() -> list[Task]:
        return tasks.copy()

    @app.post("/tareas", response_model=Task, status_code=status.HTTP_201_CREATED)
    def create_task(task: TaskCreate) -> Task:
        nonlocal next_id
        created = Task(id=next_id, titulo=task.titulo)
        tasks.append(created)
        next_id += 1
        return created

    return app


app = create_app()
