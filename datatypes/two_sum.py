from typing import List

def twosum(nums: List[int], target : int) :
    numMap = dict()
    for i in range(len(nums)):
        complement =  target - nums[i]
        if(complement in numMap):
            return [numMap[complement],i]
        numMap[nums[i]] = i
    return []

print(twosum(nums=[1,3,4,5,6],target=12))
    
examp_set = {'bharat','shankar','asapu','bharat','susmitha','loshmitha'}
is_bharat_there = 'bharat' in examp_set
print(is_bharat_there)