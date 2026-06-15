n = int(input("Enter n : "))
k = 2*n-1
for i in range(k):
    for j in range(k):
        top = i 
        left = j
        right = k-1-j 
        down = k-1-i
        x = min(top,left,down, right)
        print(n-x,end=" ")
    print()