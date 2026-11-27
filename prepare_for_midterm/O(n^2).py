numbers = [10,23,45,5,454,5,453,5]
for u in range(len(numbers)):
    for m in range(len(numbers)):
        if numbers[u] == numbers[m]:
            print(f"{numbers[u]} with number {numbers[m]}")
            