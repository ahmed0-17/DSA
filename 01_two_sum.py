def two_sum(nums:list[int],target:int)->list[int]:
    seen={}
    for index,num in enumerate(nums):
        compliment=target-num
        if compliment in seen:
            return[seen[compliment],index]
        
        seen[num]=index
        
    return []



# print(two_sum([4,5,7,18],22))    