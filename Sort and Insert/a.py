A = [5, 4, 3, 2, 1]

n = len(A)
count = 0

for i in range(1, n):
    j = i

    while j >= 1:
        count += 1

        if A[j] < A[j - 1]:
            A[j], A[j - 1] = A[j - 1], A[j]
            j -= 1
        else:
            break

print("Sorted list:", A)
print("Number of comparisons:", count)