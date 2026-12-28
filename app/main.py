# write your imports here
from people.customer import Customer
from people.cinema_staff import Cleaner
from cinema.hall import CinemaHall
from cinema.bar import CinemaBar

def cinema_visit(customers: list, hall_number: int, cleaner: str, movie: str):
    # write your code here
    cinema_hall = CinemaHall(hall_number)
    cleaner_obj = Cleaner(cleaner)

    customer_objects = [Customer(name=customer.get('name'), food=customer.get('food')) for customer in customers]   
    for customer in customer_objects:
        CinemaBar.sell_product(customer, customer.food)
    cinema_hall.movie_session(movie, customer_objects, cleaner_obj)


customers = [
    {"name": "Bob", "food": "Coca-cola"},
    {"name": "Alex", "food": "popcorn"}
]
hall_number = 5
cleaner_name = "Anna"
movie = "Madagascar"
cinema_visit(customers=customers, hall_number=hall_number, cleaner=cleaner_name, movie=movie)
# Cinema bar sold Coca-cola to Bob.
# Cinema bar sold popcorn to Alex.
# "Madagascar" started in hall number 5.
# Bob is watching "Madagascar".
# Alex is watching "Madagascar".
# "Madagascar" ended.
# Cleaner Anna is cleaning hall number 5.
