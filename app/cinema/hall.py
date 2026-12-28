class CinemaHall:
    def __init__(self, hall):
        self.hall = hall   

    def movie_session(self, movie, customers, cleaners):
        print(f"{movie} started in hall number {self.hall}")
        for customer in customers:
            customer.watch_movie(movie)  
        print(f"{movie} ended") 
        cleaners.clean_hall(self.hall)