arr = list(map(int, input("Enter numbers: ").split()))
result = []

for i in arr:
    if i not in result:
        result.append(i)

print("List without duplicates:", result)
