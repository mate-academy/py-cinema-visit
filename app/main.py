from app.bar import CinemaBar
from app.hall import CinemaHall
from app.cinema_staff import Cleaner
from app.customer import Customer


def cinema_visit(
    customers: list[dict], hall_number: int, cleaner: str, movie: str
) -> None:
    customer_instances = [
        Customer(name=c["name"], food=c["food"]) for c in customers
    ]
    cleaning_staff_instance = Cleaner(name=cleaner)
    cinema_hall_instance = CinemaHall(number=hall_number)

    for customer in customer_instances:
        CinemaBar.sell_product(customer=customer, product=customer.food)

    cinema_hall_instance.movie_session(
        movie_name=movie,
        customers=customer_instances,
        cleaning_staff=cleaning_staff_instance,
    )
