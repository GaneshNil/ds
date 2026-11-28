employees = [
    (105, "Patil", 45000), (102, "Sharma", 52000),
    (108, "Joshi", 40000), (101, "Deshmukh", 60000),
    (104, "Kulkarni", 48000), (103, "More", 42000)
]

def partition(a, low, high):
    pivot = a[high][0]
    i = low - 1
    for j in range(low, high):
        if a[j][0] <= pivot:
            i += 1
            temp = a[i]
            a[i] = a[j]
            a[j] = temp
    temp = a[i + 1]
    a[i + 1] = a[high]
    a[high] = temp
    return i + 1

def quick_sort(a, low, high):
    if low < high:
        p = partition(a, low, high)
        quick_sort(a, low, p - 1)
        quick_sort(a, p + 1, high)

def merge_sort(a, low, high):
    if low >= high:
        return
    mid = (low + high) // 2
    merge_sort(a, low, mid)
    merge_sort(a, mid + 1, high)
    b = []
    i = low
    j = mid + 1
    while i <= mid and j <= high:
        if a[i][1] <= a[j][1]:
            b.append(a[i])
            i += 1
        else:
            b.append(a[j])
            j += 1
    while i <= mid:
        b.append(a[i])
        i += 1
    while j <= high:
        b.append(a[j])
        j += 1
    for k in range(len(b)):
        a[low + k] = b[k]

quick_sort(employees, 0, len(employees) - 1)
print("Quick sort by ID:")
for e in employees:
    print(e[0], e[1], e[2])

merge_sort(employees, 0, len(employees) - 1)
print("Merge sort by name:")
for e in employees:
    print(e[0], e[1], e[2])
