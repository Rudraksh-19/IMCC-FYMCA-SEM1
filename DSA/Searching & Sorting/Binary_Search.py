def binary_search(arr, target):
    low = 0
    high = len(arr) - 1

    while(low <= high):
        mid = (low+high)//2
        if arr[mid] == target:
            return mid 
        elif arr[mid] < target:
            low = mid + 1
        elif arr[mid] > target:
            high = mid - 1
    return -1
nums = [5,7,17,23,45,59,91,98]
print("Element found at position :", binary_search(nums,59))


