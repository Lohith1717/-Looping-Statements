print("=" * 45)
print(" LOOPS PRACTICE PROGRAM ")
print("=" * 45)

print("\nNumbers from 1 to 10:\n")

for i in range(1, 11):
    print(i, end=" ")
4
print("\n\nMultiplication Table\n")

num = int(input("Enter a number to print its table: "))

for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")
