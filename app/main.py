from app.cinema.bar import buy_popcorn
from app.cinema.cash_desk import buy_ticket
from app.cinema.movie import watch_movie


def cinema_visit() -> None:
    print("I came to the cinema.")
    buy_ticket()
    buy_popcorn()
    watch_movie()
    print("I enjoyed the movie and I am going home.")
