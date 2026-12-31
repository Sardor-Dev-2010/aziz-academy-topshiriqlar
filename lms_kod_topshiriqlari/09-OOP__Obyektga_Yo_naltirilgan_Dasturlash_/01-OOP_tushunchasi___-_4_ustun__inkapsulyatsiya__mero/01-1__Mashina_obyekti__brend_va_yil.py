class Car:
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year

brand = input().strip()
year_s = input()
try:
    year = int(year_s)
except ValueError:
    year = None
if brand and year is not None and 1886 <= year <= 2100:
    car = Car(brand, year)
    print(f'CAR={car.brand} YEAR={car.year}')
else:
    print('BAD')
