def hamming_distance(x: int, y: int) -> int:
  a = bin(x)[2:]
  b = bin(y)[2:]
  c = abs(len(a)-len(b))
  if len(a) < len(b):
    a = "0" * c + a
  else:
    b = "0" * c + b
  g = 0
  for i in range(int(len(a))):
    if a[i] != b[i]:
      g+=1
  return g

  
x, y = map(int, input().split())
print(hamming_distance(x, y))