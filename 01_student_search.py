students = [
    (1, "Aarav", 8.2), (2, "Aditya", 9.0), (3, "Ananya", 8.5),
    (4, "Atharva", 7.9), (5, "Ganesh", 9.0), (6, "Isha", 8.8),
    (7, "Kabir", 7.5), (8, "Meera", 9.2), (9, "Neha", 8.1),
    (10, "Omkar", 9.0), (11, "Pranav", 8.6), (12, "Riya", 9.5),
    (13, "Shreyas", 8.4), (14, "Vedant", 7.8), (15, "Yash", 8.9)
]

def linear_search(records, target):
    for student in records:
        if student[2] == target:
            print(student[1])

def binary_search(records, target):
    # Bubble sort by SGPA before binary search.
    for i in range(len(records) - 1):
        for j in range(len(records) - 1 - i):
            if records[j][2] > records[j + 1][2]:
                temp = records[j]
                records[j] = records[j + 1]
                records[j + 1] = temp

    low = 0
    high = len(records) - 1
    first = -1
    while low <= high:
        mid = (low + high) // 2
        if records[mid][2] == target:
            first = mid
            high = mid - 1
        elif records[mid][2] < target:
            low = mid + 1
        else:
            high = mid - 1

    if first == -1:
        print("Student not found")
    else:
        i = first
        while i < len(records) and records[i][2] == target:
            print(records[i][1])
            i += 1

print("Linear search:")
linear_search(students, 9)
print("Binary search:")
binary_search(students, 9)
