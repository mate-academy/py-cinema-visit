from app.cinema.bar import CinemaBar
from app.cinema.hall import CinemaHall
from app.people.cinema_staff import Cleaner
from app.people.customer import Customer
from typing import TypedDict


class CustomerItem(TypedDict):
    name: str
    food: str


def cinema_visit(
    customers: list[CustomerItem],
    hall_number: int,
    cleaner: str,
    movie: str
) -> None:
    customers = [
        Customer(customer["name"], customer["food"]) for customer in customers
    ]
    for customer in customers:
        CinemaBar.sell_product(customer, customer.food)

    hall = CinemaHall(hall_number)
    cleaning_staff = Cleaner(cleaner)
    hall.movie_session(movie, customers, cleaning_staff)
