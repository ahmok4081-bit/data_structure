A = [9,7,8,3,6,4,10,2,1,5]
n = len(A)
count = 0
for i in range(1, n):
    j = 1
    while j >= 1:
        count += 1
        if A[j] > A[j - 1]:
            A[j], A[j - 1] = A[j - 1] - A[j]
            j -= 1
        else:
            break
print(A)
        
