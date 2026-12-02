class Customer:
    def __init__(self, name: str, food: str) -> None:
        self.name = name
        self.food = food

    def watch_movie(self, movie: str) -> None:
        print(f'{self.name} is watching "{movie}".')

        class Cleaner:
            def __init__(self, name: str) -> None:
                self.name = name

            def clean_hall(self, hall_number: int) -> None:
                print(f"Cleaner {self.name} is cleaning hall number {hall_number}.")
                from app.people.cinema_staff import Cleaner
                from app.people.customer import Customer

                class CinemaHall:
                    def __init__(self, number: int) -> None:
                        self.number = number

                    def movie_session(
                            self,
                            movie_name: str,
                            customers: list[Customer],
                            cleaning_staff: Cleaner,
                    ) -> None:
                        print(f'"{movie_name}" started in hall number {self.number}.')
                        for customer in customers:
                            customer.watch_movie(movie=movie_name)
                        print(f'"{movie_name}" ended.')
                        cleaning_staff.clean_hall(hall_number=self.number)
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
                            customer_instances = [
                                Customer(name=customer["name"], food=customer["food"])
                                for customer in customers
                            ]
                            hall = CinemaHall(number=hall_number)
                            cleaning_staff = Cleaner(name=cleaner)

                            for customer in customer_instances:
                                CinemaBar.sell_product(product=customer.food, customer=customer)

                            hall.movie_session(
                                movie_name=movie,
                                customers=customer_instances,
                                cleaning_staff=cleaning_staff,
                            )
                            cinema_visit(
                                customers=[
                                    {"name": "Bob", "food": "Coca-cola"},
                                    {"name": "Alex", "food": "popcorn"},
                                ],
                                hall_number=5,
                                cleaner="Anna",
                                movie="Madagascar",
                            )
                            # Cinema bar sold Coca-cola to Bob.
                            # Cinema bar sold popcorn to Alex.
                            # "Madagascar" started in hall number 5.
                            # Bob is watching "Madagascar".
                            # Alex is watching "Madagascar".
                            # "Madagascar" ended.
                            # Cleaner Anna is cleaning hall number 5.
