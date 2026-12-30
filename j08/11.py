# a = """
# salam
# chetori
# khoobi
# """

# print(a.strip())

car = {
    "name" : "pride",
    "brand" : "saipa",
    "model" : 131,
    "year" : 1397
    }

car["color"] = "red"

# car.update({"color" : "red"})

print(car["model"])

# print(car.get("model"))

car.pop("brand")

car.popitem()

for i in car:
    print(i, ":", car[i])

