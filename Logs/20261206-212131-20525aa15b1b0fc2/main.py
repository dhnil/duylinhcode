def sum_of_digits(n: int) -> int:
  n = str(n)
  a = 0
  for i in range (len(n)):
    a+=int(n[i])
  return a

n = int(input())
print(sum_of_digits(n))