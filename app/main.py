from app.cinema.bar import CinemaBar
from app.cinema.hall import CinemaHall
from app.people.cinema_staff import Cleaner
from app.people.customer import Customer


def cinema_visit(
    customers: list[dict],
    hall_number: int,
    cleaner: str,
    movie: str
) -> None:
    current_customers = []

    for names_current_customer in customers:
        current_customer = Customer(
            name=names_current_customer["name"],
            food=names_current_customer["food"]
        )

        current_customers.append(current_customer)

        CinemaBar.sell_product(
            product=names_current_customer["food"],
            customer=current_customer
        )

    current_cinema_hall = CinemaHall(
        number=hall_number
    )

    current_clening_staff = Cleaner(
        name=cleaner
    )

    current_cinema_hall.movie_session(
        movie_name=movie,
        customers=current_customers,
        cleaning_staff=current_clening_staff
    )
