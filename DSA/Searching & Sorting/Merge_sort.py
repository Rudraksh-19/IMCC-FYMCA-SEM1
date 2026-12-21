
def merge_sort(arr):

    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2

    lhs = merge_sort(arr[:mid])
    rhs = merge_sort(arr[mid:])

    return merge(lhs, rhs)


def merge(left, right):

    i = j = 0
    res = []

    while i < len(left) and j < len(right):

        if left[i] <= right[j]:
            res.append(left[i])
            i += 1

        else:
            res.append(right[j])
            j += 1

    while i < len(left):
        res.append(left[i])
        i += 1

    while j < len(right):
        res.append(right[j])
        j += 1

    return res


nums = [85, 35, 64, 78, 91, 34, 21, 11, 24]
print("Original Array :- ")
print(nums)

sorted_nums = merge_sort(nums)

print("Sorted Array :-")
print(sorted_nums)
