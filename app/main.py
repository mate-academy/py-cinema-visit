# write your imports here
from app.people.customer import Customer
from app.people.cinema_staff import Cleaner
from app.cinema.bar import CinemaBar
from app.cinema.hall import CinemaHall


def cinema_visit(
    customers: list,
    hall_number: int,
    cleaner: str,
    movie: str
) -> None:
    list_customers = []
    for customer in customers:
        new_customer = Customer(
            name=customer["name"],
            food=customer["food"]
        )
        CinemaBar.sell_product(customer["food"], new_customer)
        list_customers.append(new_customer)
    hall = CinemaHall(hall_number)
    cleaner_instance = Cleaner(cleaner)
    hall.movie_session(
        movie_name=movie,
        customers=list_customers,
        cleaning_staff=cleaner_instance
    )
