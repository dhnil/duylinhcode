def factorial(n: int) -> int:
  a = 1
  if n == 0:
     return 1
  else:
    for i in range(1, n+1):
      a*=i
  return a
  

n = int(input())
print(factorial(n))