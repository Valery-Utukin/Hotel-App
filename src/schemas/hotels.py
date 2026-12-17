from pydantic import BaseModel, Field


class HotelAdd(BaseModel):
    """
    Схема для добавления отеля. Используется методами POST и PUT в api/hotels.py
    """
    title: str = Field(max_length=100)
    location: str = Field(max_length=100)


class Hotel(HotelAdd):
    """
    Схема для получения объекта отеля из БД. Нужно для реализации Data Mapper'а
    """
    id: int


class HotelPatch(BaseModel):
    title: str | None = Field(None, max_length=100)
    location: str | None = Field(None, max_length=100)