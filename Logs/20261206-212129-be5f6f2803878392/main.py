def uoc(x):
  a = []
  if x == 1:
    return [1]
  else:
    for i in range(1, x):
      if x%i == 0:
        a.append(i)
  return a



def is_perfect_number(x:int) -> bool:
  b = uoc(x)
  c = 0
  for i in range(len(b)):
    c+=b[i]
  if x == 1:
    return False
  elif c == x:
    return True
  return False

x = int(input())
print(is_perfect_number(x))