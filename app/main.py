from app.cinema.bar import CinemaBar
from app.cinema.customer import Customer
from app.cinema.hall import CinemaHall
from app.cinema.cinema_staff import Cleaner


def cinema_visit(
    customers: list,
    hall_number: int,
    cleaner: str,
    movie: str
) -> None:
    customer_list = []

    for customer in customers:
        customer_obj = Customer(
            customer["name"],
            customer["food"]
        )
        customer_list.append(customer_obj)

        CinemaBar.sell_product(
            product=customer_obj.food,
            customer=customer_obj
        )

    hall = CinemaHall(hall_number)
    cleaning_staff = Cleaner(cleaner)

    hall.movie_session(
        movie_name=movie,
        customers=customer_list,
        cleaning_staff=cleaning_staff
    )
