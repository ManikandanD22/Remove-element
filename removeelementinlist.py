num = [1, 2, 3, 2, 1, 3, 4, 2, 5, 6, 7, 1, 2, 3]
num.sort()
val = 2
new_num = []
for i in range(len(num)):
    if num[i] != val:
        new_num.append(num[i])
print(new_num)