arr = list(map(int, input("Enter numbers: ").split()))
result = []
zeros = 0

for i in arr:
    if i == 0:
        zeros += 1
    else:
        result.append(i)

for i in range(zeros):
    result.append(0)

print("Modified list:", result)
