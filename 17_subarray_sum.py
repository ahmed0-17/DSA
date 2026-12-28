def subarray_sum(nums: list[int], k: int) -> int:
    count = 0
    prefix_sum = 0
    # 0 sum ek baar shuru mein maujood hai (empty prefix)
    seen = {0: 1}

    for num in nums:
        prefix_sum += num
        needed = prefix_sum - k

        if needed in seen:
            count += seen[needed]

        seen[prefix_sum] = seen.get(prefix_sum, 0) + 1

    return count




print(subarray_sum([1,2,3,4],9))