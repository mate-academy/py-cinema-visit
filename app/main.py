from app.cinema.bar import CinemaBar
from app.cinema.hall import CinemaHall
from app.people.cinema_staff import Cleaner
from app.people.customer import Customer


def cinema_visit(
    customers: list,
    hall_number: int,
    cleaner: str,
    movie: str,
) -> None:
    visitors = [
        Customer(name=person["name"], food=person["food"])
        for person in customers
    ]
    for visitor in visitors:
        CinemaBar.sell_product(product=visitor.food, customer=visitor)

    hall = CinemaHall(hall_number)
    cleaning_staff = Cleaner(cleaner)
    hall.movie_session(
        movie_name=movie,
        customers=visitors,
        cleaning_staff=cleaning_staff,
    )
