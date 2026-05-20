class Restaurant():
    def __init__(self, restaurant_name, cuisine_type, rating = 'none'):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.rating = rating

    def describe_restaurant(self):
        print(f"Название ресторана: {self.restaurant_name}")
        print(f"Кухня: {self.cuisine_type}")

    def rating_restaurant(self):
        rating = input('Пожалуйста, оцените ресторан от 1 до 10: ')
        print(f'Рейтинг: {rating}')

newRestaurant = Restaurant('HopHead', 'мексиканская')
oldRestaurant = Restaurant('Koreana', 'корейская')
timelessRestaurant = Restaurant('Старик Хинкалыч', 'грузинская')

newRestaurant.describe_restaurant()
newRestaurant.rating_restaurant()
oldRestaurant.describe_restaurant()
oldRestaurant.rating_restaurant()
timelessRestaurant.describe_restaurant()
timelessRestaurant.rating_restaurant()