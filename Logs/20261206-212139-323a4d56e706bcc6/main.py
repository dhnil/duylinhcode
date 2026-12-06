def uses_only(word: str, available: str) -> bool:
  available = available.lower()
  word = word.lower()
  b = list(set(word))
  for i in range(len(b)):
    if b[i] in available:
      pass
    else:
      return False
  return True
    

def uses_all(word: str, required: str) -> bool:
  word = word.lower()
  required = required.lower()
  b = list(set(required))
  for i in range(len(b)):
    if b[i] in word:
      pass
    else:
      return False
  return True

word = input()
letters = input()
print(uses_only(word, letters))
print(uses_all(word, letters))