#itterative using the for loop
# def walk(steps):
#     for step in range(1, steps +1):
#         print(f"you take a {step}")

# #invoke the function
# walk(100)
#recursion = a function that calls itself from within helps to visualize a complex problem into basic steps, 
# which can be solvedimore easily iteratively or recursively
#resursive
def walk(steps):
    #base case
    if steps == 0 :
        return 
    #recurtion
    walk(steps - 1 )
    print(f"You take step {steps}")
walk(5)


#out put go up or down
def walk(steps):
    if steps == 0:
        return

    print(f"You take step {steps}")
    walk(steps - 1)

walk(5)