n = int(input("Enter n : "))
for i in range(n):
    if i % 3 != 0  and i % 5 != 0:
        print(i,end=" ")