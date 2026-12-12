def max_area(height: list[int]) -> int:
    left = 0
    right = len(height) - 1
    max_water = 0

    while left < right:
        width = right - left
        current_height = min(height[left], height[right])
        area = width * current_height

        if area > max_water:
            max_water = area

        if height[left] < height[right]:
            left += 1
        else:
            right -= 1

    return max_water



print(max_area([1,2,4,4,5,6]))