arr1 = list(map(int, input("Enter first list: ").split()))
arr2 = list(map(int, input("Enter second list: ").split()))
result = []

for i in arr1:
    result.append(i)

for i in arr2:
    result.append(i)

print("Merged list:", result)
