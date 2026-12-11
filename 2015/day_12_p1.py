import re

input = open("12input").read()

nums = re.findall(r'-?\d+', input)

addition = 0
for x in range(len(nums)):
    addition += int(nums[x])
    
print(addition)
