#second largest digit 

def secondlargest(nums):
    first = second = float('-inf')
    for n in nums:
        if n > first:
            first, second = n, first
        elif n != first and n > second:
            second = n 

    return  None if second == float("-inf") else second
        
print(secondlargest([10, 10, 10, 10, 10, 10]))
print(secondlargest([10, 10, 10, 10, 9, 9]))
print(secondlargest([10, 34, 10, 43, 22, 10]))