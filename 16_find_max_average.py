def find_max_average(nums: list[int], k: int) -> float:
    # Step 1: Pehli window (index 0 se k-1 tak) ka sum nikalo
    window_sum = sum(nums[:k])
    max_sum = window_sum

    # Step 2: Window ko 1-1 step aage slide karo
    for i in range(k, len(nums)):
        # Naya element (nums[i]) add karo, purana bahar wala (nums[i - k]) nikaalo
        window_sum += nums[i] - nums[i - k]
        if window_sum > max_sum:
            max_sum = window_sum

    return max_sum / k
