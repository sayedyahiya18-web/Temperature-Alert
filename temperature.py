temp=float(input("Enter temperature in Celsius: "))
if temp>30:
    print("Status : Hot")
elif temp<25 and temp<=30:
    print("Status : Normal")
else:
    print("Status : Cold")
fahrenheit=(temp*9/5)+32
print("Temperature in Fahrenheit:",fahrenheit)

