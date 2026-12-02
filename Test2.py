def cal_avg(a):
    total = 0
    count = 0

    for i in a:
        total += i
        count += 1

    avg = total / count
    return avg

def cal_med(a):
    data = []

    for i in a:
        data.append(i)

    for i in range(len(data)):
        for j in range(i + 1, len(data)):
            if data[i] > data[j]:
                data[i], data[j] = data[j], data[i]

    n = len(data)
    mid = n // 2

    if n % 2 == 0:
        med = (data[mid - 1] + data[mid]) / 2
    else:
        med = data[mid]

    return med

def cal_mode(a):
    max_count = 0
    mode = a[0]

    for i in a:
        count = 0

        for j in a:
            if i == j:
                count += 1

        if count > max_count:
            max_count = count
            mode = i

    if max_count == 1:
        return "No mode"

    return mode



sample = [4, 6, 3, 7]

result_avg = cal_avg(sample)
result_med = cal_med(sample)
result_mode = cal_mode(sample)

print("Average:", result_avg)
print("Median:", result_med)
print("Mode:", result_mode)