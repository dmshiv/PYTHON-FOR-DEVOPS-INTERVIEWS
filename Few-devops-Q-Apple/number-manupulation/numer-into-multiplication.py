numbers = [1, 2, 5, 6, 7, 3, 8]
target = 15

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] * numbers[j] == target:
            print(numbers[i], numbers[j])