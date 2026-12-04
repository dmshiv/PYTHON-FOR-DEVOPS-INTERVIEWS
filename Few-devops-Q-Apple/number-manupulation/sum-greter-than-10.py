numbers = [1, 2, 5, 6, 7, 3, 8]

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] + numbers[j] > 10:
            print(numbers[i], numbers[j])