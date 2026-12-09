arr1 = list(map(int, input("Enter first list: ").split()))
arr2 = list(map(int, input("Enter second list: ").split()))
common = []

for i in arr1:
    if i in arr2 and i not in common:
        common.append(i)

print("Common elements:", common)
