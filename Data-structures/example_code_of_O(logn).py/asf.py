def count_halvings(n: int) -> int:
    steps = 0
    val = n

    while val > 1:
        val //= 2 
        steps += 1

    return steps
n = 64
print(f"Steps taken to reduce {n} to 1: {count_halvings(n)}") 