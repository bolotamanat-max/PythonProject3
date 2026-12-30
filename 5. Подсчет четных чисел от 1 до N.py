def is_even(n):
    return n % 2 == 0

n = int(input())
count = 0
for i in range(1, n + 1):
    if is_even(i):
        count += 1

print(f"Even count = {count}")
