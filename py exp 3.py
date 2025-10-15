def selection_sort(arr):
    # Traverse through all array elements
    for i in range(len(arr)):
        # Assume the minimum is the first element
        min_index = i

        # Check the rest of the array for a smaller element
        for j in range(i + 1, len(arr)):
            if arr[j] < arr[min_index]:
                min_index = j  # Update index of the smallest element

        # Swap the found minimum element with the first element
        arr[i], arr[min_index] = arr[min_index], arr[i]

    return arr


# Example usage
numbers = [64, 25, 12, 22, 11]
print("Original list:", numbers)
sorted_numbers = selection_sort(numbers)
print("Sorted list:", sorted_numbers)
