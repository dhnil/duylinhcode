def uses_only(word, letters):
    word = word.lower()
    letters = letters.lower()

    for char in word:
        if char not in letters:
            return False
    return True


def uses_all(word, letters):
    word = word.lower()
    letters = letters.lower()

    for char in letters:
        if char not in word:
            return False
    return True


def check_word(word, letters, required):
    word = word.lower()
    letters = letters.lower()
    required = required.lower()

    return len(word) >= 4 and required in word and uses_only(word, letters)


def word_score(word, letters, required):
    if not check_word(word, letters, required):
        return 0

    score = 1 if len(word) == 4 else len(word)

    if uses_all(word, letters):
        score += 7

    return score


letters = input()
required = input()
n = int(input())

total = 0

for _ in range(n):
    word = input()
    score = word_score(word, letters, required)
    print(word, score)
    total += score

print("Total:", total)