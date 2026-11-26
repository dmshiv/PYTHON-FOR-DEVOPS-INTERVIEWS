#Q.
numbers = [1, 2, 5, 6, 7, 3, 8]
target = 6

# Pick the first number one by one
for i in range(len(numbers)):
    # Pick a second number that comes after the first one
    for j in range(i + 1, len(numbers)):
        
        # Check if their sum equals the target (6)
        if numbers[i] + numbers[j] == target:
            print(f"{numbers[i]} + {numbers[j]} = {target}")