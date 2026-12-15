#all zero to the left

def move_zeros_left(nums):
    pos = len(nums) - 1 
    for i in range(len(nums) - 1, -1, -1):
        if nums[i] != 0:
            nums[pos], nums[i] = nums[i], nums[pos]
            pos -= 1
    return nums

print(move_zeros_left([0, 1, 0, 3, 12]))  