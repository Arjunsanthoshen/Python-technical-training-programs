n = int(input("Enter n : "))
if n % 3 == 0 and n % 5 == 0:
    print("divisble by both 3 and 5")
elif n % 3 == 0 :
    print("divisble by 3")
elif n % 5 == 0 :
    print("divisble by 5")
else:
    print("not divisible by 3 and 5")