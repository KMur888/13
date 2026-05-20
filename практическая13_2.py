class Restaurant():
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        print(f"Название ресторана: {self.restaurant_name}")
        print(f"Кухня: {self.cuisine_type}")

newRestaurant = Restaurant('HopHead', 'мексиканская')
oldRestaurant = Restaurant('Koreana', 'корейская')
timelessRestaurant = Restaurant('Старик Хинкалыч', 'грузинская')

newRestaurant.describe_restaurant()
oldRestaurant.describe_restaurant()
timelessRestaurant.describe_restaurant()