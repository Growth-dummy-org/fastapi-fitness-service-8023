from pydantic import BaseModel


class Fitness(BaseModel):
    id: int
    name: str
    done: bool = False
    owner: str | None = None
