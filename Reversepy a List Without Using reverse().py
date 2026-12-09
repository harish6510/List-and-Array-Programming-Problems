arr = list(map(int, input("Enter numbers: ").split()))
rev = []

for i in range(len(arr)-1, -1, -1):
    rev.append(arr[i])

print("Reversed list:", rev)
