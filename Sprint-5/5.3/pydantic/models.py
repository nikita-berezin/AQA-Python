from pydantic import BaseModel, Field, model_validator
from datetime import date


class Book(BaseModel):
    title: str = Field(min_length=1)
    author: str
    pages: int = Field(gt=0, strict=True)
    description: str | None = None


class Address(BaseModel):
    city: str = Field(min_length=1)
    street: str


class Customer(BaseModel):
    name: str
    address: Address


class BookingDates(BaseModel):
    checkin: date
    checkout: date

    @model_validator(mode="after")
    def check_date_order(self):
        if self.checkout <= self.checkin:
            raise ValueError("Дата выезда должна быть позже даты заезда")

        return self


class Booking(BaseModel):
    firstname: str
    lastname: str
    totalprice: int = Field(strict=True)
    depositpaid: bool = Field(strict=True)
    bookingdates: BookingDates
    additionalneeds: str | None = None

class CreatedBooking(BaseModel):
    bookingid: int = Field(gt=0, strict=True)
    booking: Booking
