data = [4, 6, 3, 7, 2, 5]

for i in range(len(data)):
    for j in range(i + 1, len(data)):
        if data[i] > data[j]:
            data[i], data[j] = data[j], data[i]

print("Sorted list:", data)

