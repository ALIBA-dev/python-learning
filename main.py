from fastapi import FastAPI
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import DeclarativeBase, Session

app = FastAPI()
engine = create_engine("sqlite:///zakazy.db")

class Base(DeclarativeBase):
    pass

class Zakaz(Base):
    __tablename__ = "zakazy"
    id = Column(Integer, primary_key=True)
    klient = Column(String)
    kolichestvo = Column(Integer)

Base.metadata.create_all(engine)

@app.get("/")
def glavnaya():
    return {"soobshenie": "Сервер работает!"}

@app.post("/zakaz")
def dobavit_zakaz(klient: str, kolichestvo: int):
    with Session(engine) as session:
        zakaz = Zakaz(klient=klient, kolichestvo=kolichestvo)
        session.add(zakaz)
        session.commit()
    return {"status": "Заказ добавлен!"}

@app.get("/zakazy")
def vse_zakazy():
    with Session(engine) as session:
        zakazy = session.query(Zakaz).all()
        return [{"id": z.id, "klient": z.klient, "kolichestvo": z.kolichestvo} for z in zakazy]