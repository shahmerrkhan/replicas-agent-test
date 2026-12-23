def average(numbers):
    return sum(numbers) / len(numbers)

def is_adult(age):
    return age > 18

def slugify(title):
    return title.lower().replace(" ", "-")

def discount(price, percent):
    return price - (price * percent / 100)
