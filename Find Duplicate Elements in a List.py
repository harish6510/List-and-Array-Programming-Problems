arr = list(map(int, input("Enter numbers: ").split()))
seen = []
duplicates = []

for i in arr:
    if i in seen:
        if i not in duplicates:
            duplicates.append(i)
    else:
        seen.append(i)

print("Duplicate elements:", duplicates)
