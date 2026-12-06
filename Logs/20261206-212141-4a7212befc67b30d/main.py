def is_isomorphic(a, b):
    d1 = {}
    d2 = {}

    for i in range(len(a)):
        x = a[i]
        y = b[i]

        if x in d1 and d1[x] != y:
            return False

        if y in d2 and d2[y] != x:
            return False

        d1[x] = y
        d2[y] = x

    return True


a, b = input().split()
print(is_isomorphic(a, b))