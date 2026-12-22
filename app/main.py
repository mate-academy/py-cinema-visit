# write your imports here

from app.cinema.bar import CinemaBar
from app.cinema.hall import CinemaHall
from app.people.customer import Customer
from app.people.cinema_staff import Cleaner


def cinema_visit(
    customers: list[dict[str, str]],
    hall_number: int,
    cleaner: str,
    movie: str
) -> None:
    customer = []
    for cs in range(0, len(customers)):
        customer.append(Customer(customers[cs]["name"], customers[cs]["food"]))
    hall = CinemaHall(hall_number)
    clean_staff = Cleaner(cleaner)
    for cs in range(0, len(customer)):
        CinemaBar.sell_product(customer[cs].food, customer[cs])
    hall.movie_session(movie, customer, clean_staff)
