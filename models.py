from sqlalchemy import Column, Integer, String
from database import Base

class News(Base):
    __tablename__ = "news"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    date = Column(String)
    topic = Column(String)
    summary = Column(String)