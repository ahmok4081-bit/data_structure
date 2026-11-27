# write the program that seraching for the binary num in the list
number = [1,2,3,4,5,6,7,8,9,10]
target = 6
left = 0
right = len(number) -1
# find the mid number 
while left <= right:
    mid = (left + right) // 2


    if number[mid] == target:
        print(f"have been found.  {mid}")
        break
    elif number[mid] < target:
        left = mid + 1
    else :
        right = mid - 1