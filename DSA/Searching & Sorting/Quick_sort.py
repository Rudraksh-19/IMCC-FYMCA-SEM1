def partition(arr, low, high):
    pivot = arr[low]
    i = low + 1
    j = high

    while True:

        while i <= high and arr[i] <= pivot:
            i += 1

        while j >= low and arr[j] > pivot:
            j -= 1

        if i < j:
            arr[i], arr[j] = arr[j], arr[i]
        else:
            break

    arr[low], arr[j] = arr[j], arr[low]

    return j


def quick_sort(arr, low, high):
    if low < high:
        p = partition(arr, low, high)

        quick_sort(arr, low, p - 1)  # Sorting LHS
        quick_sort(arr, p + 1, high) # Sorting RHS


nums = [7,50,98,76,23,31,45]
print("Original Array :-")
print(nums)
quick_sort(nums, 0, len(nums) - 1)
print("Sorted Array :- ")
print(nums)
