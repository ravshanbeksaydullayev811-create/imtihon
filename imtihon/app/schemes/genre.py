from pydantic import BaseModel

class ResponseGenre(BaseModel):
    id:int
    name:str


class CreateGenre(BaseModel):
    name: str



class UpdateGenre(CreateGenre):
    pass
