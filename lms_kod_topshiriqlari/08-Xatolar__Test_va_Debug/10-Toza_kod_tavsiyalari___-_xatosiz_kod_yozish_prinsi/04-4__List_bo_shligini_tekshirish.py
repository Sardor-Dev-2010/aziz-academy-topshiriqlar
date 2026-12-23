n = int(input())
nums = [int(input()) for _ in range(n)]
print(0 if not nums else max(nums))
