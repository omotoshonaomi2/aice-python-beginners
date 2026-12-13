cities = {
        "Lagos": {  
        "country": "Nigeria",
        "population": 15000000,
        "region": "South-west"
        },
        "Accra": {
            "country": "Ghana",
            "population": 5000000,
            "region": "West Africa"
        },
        "Nairobi": {
            "country": "Kenya",
            "population": 4500000,
            "region": "East Africa"
        }
}

total_population = 0

for city, details in cities.items():
    print(f"City: {city}, country: {details['country']}, population:{details['population']},Region: {details['region']}")

    total_population += details["population"]

print(f"Total Population: {total_population}")
