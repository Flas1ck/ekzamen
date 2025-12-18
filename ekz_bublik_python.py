def product_between_min_max(arr):
    min_i = 0
    max_i = 0
    for i in range(len(arr)):
        if arr[i] < arr[min_i]:
            min_i = i
        if arr[i] > arr[max_i]:
            max_i = i
    start = min(min_i, max_i) + 1
    end = max(min_i, max_i)
    product = 1
    for i in range(start, end):
        product *= arr[i]
    return product
def sort_desc(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] < arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr
n = int(input("Введіть кількість елементів: "))
arr = []
for _ in range(n):
    arr.append(float(input()))
print(product_between_min_max(arr))
print(sort_desc(arr))
