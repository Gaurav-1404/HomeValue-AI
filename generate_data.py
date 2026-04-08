import pandas as pd
import random

cities = {
    "Mumbai": ["Bandra", "Andheri"],
    "Delhi": ["Dwarka", "Rohini"]
}

data = []

for _ in range(10000):
    city = random.choice(list(cities.keys()))
    locality = random.choice(cities[city])
    
    area = random.randint(800, 3000)
    bhk = random.randint(1, 5)
    bathroom = random.randint(1, 4)
    
    price = area * 10000
    
    data.append([city, locality, area, bhk, bathroom, price])

df = pd.DataFrame(data, columns=["city", "locality", "area", "bhk", "bathroom", "price"])
df.to_csv("test.csv", index=False)

print("DONE")