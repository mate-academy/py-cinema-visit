from app.cinema.bar import CinemaBar
from app.cinema.hall import CinemaHall
from app.people.customer import Customer
from app.people.cinema_staff import Cleaner


def cinema_visit(
        customers: list[dict],
        hall_number: int,
        cleaner: str,
        movie: str,
) -> None:
    visitors = [
        Customer(name=data["name"], food=data["food"])
        for data in customers
    ]

    for visitor in visitors:
        CinemaBar.sell_product(
            product=visitor.food,
            customer=visitor,
        )

    hall = CinemaHall(hall_number)
    cleaning_staff = Cleaner(cleaner)

    hall.movie_session(
        movie_name=movie,
        customers=visitors,
        cleaning_staff=cleaning_staff,
    )
