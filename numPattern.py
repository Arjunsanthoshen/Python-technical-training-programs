n = int(input("Enter n : "))
end = 2*n - 1
for i in range(n):
    num = 2*i+1
    for j in range(n):
        print(num,end=" ")
        num += 2
        if num > end :
            num = 1
    print()