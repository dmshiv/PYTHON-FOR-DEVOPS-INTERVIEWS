
num = [1, 2, 5, 6, 7, 3, 8]

tar = 15

for i in range(len(num)):
    for j in range(i+1, len(num)):
        if num[i] * num[j] == tar:
            print(f"{num[i]} * {num[j]} = {tar}")
