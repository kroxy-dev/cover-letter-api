from pydantic import BaseModel,ConfigDict
class ApplicationCreate (BaseModel):
    job_title :str
    company:str
    background:str

class ApplicationResponse (BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id:int
    job_title :str
    company:str
    background:str
    cover :str
    
