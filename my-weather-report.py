city = "Mumbai"
temperature = float(input("enter today's temperature in Celsius: "))
print("city: ", city)
print("temperature: ", temperature)
if temperature > 30:

    print("It's a hot day in", city)

elif temperature < 10:
    print("It's a cold day in", city)

else:
    print("It's a pleasant day in", city)