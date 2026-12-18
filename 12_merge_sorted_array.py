def merge_sorted_array(array_1: list[int], m: int, array_2: list[int], n: int) -> list[int]:
    p1 = m - 1          # array_1 ke valid elements ka end
    p2 = n - 1          # array_2 ke valid elements ka end
    p = m + n - 1       # array_1 ka absolute end

    while p2 >= 0:
        if p1 >= 0 and array_1[p1] > array_2[p2]:
            array_1[p] = array_1[p1]
            p1 -= 1
        else:
            array_1[p] = array_2[p2]
            p2 -= 1
        p -= 1

    return array_1



print(merge_sorted_array([1,2,3,0,0,0],3,[4,5,6],3))