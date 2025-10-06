temp=float(input("Enter temperature in Celsius: "))
if temp>30:
    print("Status : Hot")
elif temp<10 and temp<=30:
    print("Status : Normal")
else:
    print("Status : Cold")

