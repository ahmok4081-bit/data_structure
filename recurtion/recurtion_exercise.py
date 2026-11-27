#Write a recursive function that counts down from n to 1, then prints "Done!".
#Expected output for countdown(5):
def countdown(down):
    #base case
    if down == 0:
        return
    # recursive case
    print(down)
    countdown(down - 1)
    
countdown(10)