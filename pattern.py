n = int(input("Enter n : "))
for i in range(n):
    for _ in range(n-i-1):
        print("-",end=" ")
    for _ in range(i+1):
        print("*",end=" ")
    print()


'''
n = int(input("Enter n : "))
for i in range(n):
    print("- "*(n-i-1) + "* "*(i+1))
'''