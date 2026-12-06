def is_prime_number(x:int) -> bool:
    if x<=1:
      return False
    for i in range(2, int(x**1/2)):
      if x%i == 0:
        return False
    return True

x = int(input())
print(is_prime_number(x))