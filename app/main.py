from app.people.customer import Customer
from app.cinema.hall import CinemaHall
from app.cinema.bar import CinemaBar
from app.people.cinema_staff import Cleaner


def cinema_visit(
    customers: list,
    hall_number: int,
    cleaner: str,
    movie: str,
) -> None:
    customer_list = []
    for customer in customers:
        new_customer = Customer(customer["name"], customer["food"])
        customer_list.append(new_customer)
        CinemaBar.sell_product(new_customer.food, new_customer)

    cleaner_instance = Cleaner(cleaner)
    cinema_hall = CinemaHall(hall_number)
    cinema_hall.movie_session(movie, customer_list, cleaner_instance)
