arr = list(map(int, input("Enter numbers: ").split()))
smallest = float("inf")
second = float("inf")

for i in arr:
    if i < smallest:
        second = smallest
        smallest = i
    elif i < second and i != smallest:
        second = i

if second == float("inf"):
    print("No second-smallest element")
else:
    print("Second-smallest element:", second)
