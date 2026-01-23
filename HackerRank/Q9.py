# Find the Runner-Up Score!
if __name__ == '__main__':
    n = int(input())
    arr = list(map(int, input().split()))

    max_arr = max(arr)
    arr = [s for s in arr if s != max_arr]
    print(max(arr))
