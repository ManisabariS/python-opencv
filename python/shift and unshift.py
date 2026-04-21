from logging import exception

nums = [1,2,3,4,5]
nums.insert(0,6)
print(nums, len(nums))
nums.remove(6)
print(nums, len(nums))
nums.pop(0)
print(nums, len(nums))
try:
    nums.remove(6)
    print(nums, len(nums))
except Exception as e:
    print('error:',e)
del nums[2]
print(nums, len(nums))