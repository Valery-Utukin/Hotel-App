from datetime import date

from sqlalchemy import select

from src.models.rooms import RoomsORM
from src.repositories.base import BaseRepository
from src.repositories.utils import rooms_ids_for_booking
from src.schemas.hotels import Hotel
from src.models.hotels import HotelsORM


class HotelRepository(BaseRepository):
    model = HotelsORM
    schema = Hotel

    async def get_filtered_by_time(
            self,
            date_from: date,
            date_to: date,
            title: str | None = None,
            location: str | None = None,
            limit: int = 10,
            offset: int = 0,
    ):
        rooms_ids_to_get = rooms_ids_for_booking(
            date_from=date_from,
            date_to=date_to,
        )
        hotels_ids_to_get = (
            select(RoomsORM.hotel_id)
            .select_from(RoomsORM)
            .filter(RoomsORM.id.in_(rooms_ids_to_get))
        )
        if title:
            hotels_ids_to_get = hotels_ids_to_get.where(self.model.title.ilike(f"%{title}%"))
        if location:
            hotels_ids_to_get = hotels_ids_to_get.where(self.model.location.ilike(f"%{location}%"))

        return await self.get_filtered(
            self.model.id.in_(hotels_ids_to_get),
            limit=limit,
            offset=offset,
        )
