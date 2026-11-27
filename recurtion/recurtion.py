#itterative using the for loop
# def walk(steps):
#     for step in range(1, steps +1):
#         print(f"you take a {step}")

# #invoke the function
# walk(100)
#resurtion
def walk(steps):
    print(f"You take step {steps}")
    walk(steps - 1 )
walk(100)