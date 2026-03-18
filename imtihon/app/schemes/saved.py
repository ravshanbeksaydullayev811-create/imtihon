from pydantic import BaseModel

class ResponseSaved(BaseModel):
    id: int
    book_id: int
    added_time: int



class CreateSaved(BaseModel):
    book_id:int
    added_time:int



class UpdateSaved(CreateSaved):
    pass