
from pydantic import BaseModel

class NewsItem(BaseModel):
    title: str
    date: str 
    topic: str
    summary: str

    class Config:
        from_attributes = True  
 
 