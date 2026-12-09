arr = list(map(int, input("Enter numbers: ").split()))
n = len(arr) + 1

expected = n * (n + 1) // 2
actual = 0

for i in arr:
    actual += i

missing = expected - actual

print("Missing number:", missing)
