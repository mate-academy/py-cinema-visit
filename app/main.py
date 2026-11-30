from app.cinema.bar import CinemaBar
from app.cinema.hall import CinemaHall
from app.people.customer import Customer
from app.people.cinema_staff import Cleaner


def cinema_visit(
        customers: list, hall_number: int, cleaner: str, movie: str
) -> None:
    cleaner_people = Cleaner(cleaner)

    customers_people = []
    for customer_item in customers:
        customers_human = Customer(
            customer_item["name"], customer_item["food"]
        )
        customers_people.append(customers_human)
        CinemaBar.sell_product(customers_human.food, customers_human)

    hall = CinemaHall(hall_number)
    hall.movie_session(movie, customers_people, cleaner_people)
