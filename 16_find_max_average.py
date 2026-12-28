def find_max_avg(nums:list[int],k:int)->float:
    n=len(nums)
    if k>n or k<=0:
        raise("Invalid value for k")
    window_sum=sum(nums[:k])
    max_sum=window_sum
    for i in range(k,n):
        window_sum+=nums[k]-nums[i-k]
        if window_sum > max_sum :
            max_sum=window_sum
            
    return max_sum/k         
        
        
        
        
        