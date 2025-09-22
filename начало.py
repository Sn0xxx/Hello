n = int(input())
result = ''

for i in range(1, 2 * n + 1):
    if i <= n:
        result += str(i)
    else:
        result += str(2 * n - i + 1)

print(result)
