#second largest digit 

def secondlargest(nums):
    first = second = float('-inf')
    for n in nums:
        if n > first:
            first, second = n, first
        elif n != first and n > second:
            second = n 
    return second 

print(secondlargest([10, 20, 4, 45, 99]))

