#Write a recursive function that counts down from n to 1, then prints "Done!".
#Expected output for countdown(5):
# def countdown(down):
#     #base case
#     if down == 0:
#         return
#     # recursive case
#     print(down)
#     countdown(down - 1)
    
# countdown(10)
#countup 
# def countup(up):
#     #base case
#     if up == 10:
#         return
#     #recursive case
    
#     countup(up + 1)
#     print(up)
# countup(1)
#Exercise 3: Sum of numbers
#Write a recursive function that calculates the sum of all integers from 1 to n.
# def sum(number):
#     #base case
#     if number <= 0:
#         return 0
#     # recursive
#     return number + sum(number - 1)
# print(sum(10))
#Write a recursive function that calculates the sum of all integers from 1 to n.
def factorial(fac):
    #bese case
    if fac == 0 or fac == 1 :
        return 1
    #recursive case
    return fac * factorial(fac - 1)
