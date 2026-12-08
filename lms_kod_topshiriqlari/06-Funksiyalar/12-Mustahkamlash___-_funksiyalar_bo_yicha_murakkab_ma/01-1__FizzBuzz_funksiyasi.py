def fizzbuzz(x):
    if x % 15 == 0:
        return "FizzBuzz"
    if x % 3 == 0:
        return "Fizz"
    if x % 5 == 0:
        return "Buzz"
    return str(x)

n = int(input())
for i in range(1, n + 1):
    print(fizzbuzz(i))