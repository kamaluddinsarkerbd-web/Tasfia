print("Fibonacci Series Genaretor")
n = int(input("Enter How Many Numbers You Want: "))
a = 0
b = 1
print("Fibonacci Series: ")
for i in range(n):
    print(a, end=" ")
    c = a + b
    a = b
    b = c
print("\nTotal Number Generated: ",n)
print("\nThank You For Using My Project!")