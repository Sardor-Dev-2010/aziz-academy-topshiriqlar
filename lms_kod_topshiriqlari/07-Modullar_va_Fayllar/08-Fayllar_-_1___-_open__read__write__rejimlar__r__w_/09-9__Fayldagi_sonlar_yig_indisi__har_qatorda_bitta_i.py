n = int(input())
nums = [int(input()) for _ in range(n)]
with open('task9.txt', 'w') as f:
    for x in nums:
        f.write(str(x) + '\n')
total = 0
with open('task9.txt') as f:
    for line in f:
        total += int(line.strip())
print(total)
