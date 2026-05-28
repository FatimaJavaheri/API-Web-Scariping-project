from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from bs4 import BeautifulSoup

from database import engine, SessionLocal
from models import Base, News
from schemas import NewsItem


Base.metadata.create_all(bind=engine)

app = FastAPI()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()



def scrap_news():
    with open("news.html", "r", encoding="utf-8") as f:
        soup = BeautifulSoup(f.read(), "html.parser")

    articles = soup.find_all("article", class_="news")
    news_list = []


    def safe_text(parent, selector):
        tag = parent.find(selector)
        return tag.get_text(strip=True) if tag and tag.get_text(strip=True) else None

    for article in articles: 
        title_tag=article.find("h2", class_="title")
        title = title_tag.get_text(strip=True) if title_tag else None

        if not title :
            continue

        item = NewsItem(
            title=title,
            date=safe_text(article, "p.date"),
            topic=safe_text(article, "p.topic"),
            summary=safe_text(article, "p.summary"),
        )
        news_list.append(item)

    return news_list


@app.get("/post_to_sql")
def post_news(db: Session = Depends(get_db)):
    news_data = scrap_news()

    inserted = 0 
    skipped = 0

    for item in news_data:
        exists = db.query(News).filter(News.title == item.title).first()
        if exists :
            skipped += 1
            continue

        news = News(
            title=item.title,
            date=item.date,
            topic=item.topic,
            summary=item.summary
        )
        db.add(news)
        inserted += 1
    db.commit()

    return {"message": "News saved successfully", "inserted": inserted, "skipped" : skipped}




@app.get("/show_all_news", response_model=list[NewsItem])
def show_news(db: Session = Depends(get_db)):
    return db.query(News).all()


