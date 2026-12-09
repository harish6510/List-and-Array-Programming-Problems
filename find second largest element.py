arr = list(map(int, input("Enter numbers: ").split()))
largest = float("-inf")
second = float("-inf")

for i in arr:
    if i > largest:
        second = largest
        largest = i
    elif i > second and i != largest:
        second = i

if second == float("-inf"):
    print("No second-largest element")
else:
    print("Second-largest element:", second)
