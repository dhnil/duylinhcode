def index_of_k(arr, k) -> int:
  if k in arr:
    return arr.index(k)+1
  else:
    return -1

if __name__ ==  "__main__":
    arr = list(map(int, input().split()))
    k = int(input())
    print (index_of_k(arr, k))