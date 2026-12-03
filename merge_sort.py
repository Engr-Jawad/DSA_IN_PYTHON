def merge(left, right):
    """Merges two sorted lists into one sorted list."""
    merged = []
    i = 0  # Index for left array
    j = 0  # Index for right array

    # Compare and merge elements
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    # Append remaining elements (if any)
    merged.extend(left[i:])
    merged.extend(right[j:])
    
    return merged

def merge_sort(arr):
    """Sorts an array using the Merge Sort algorithm."""
    n = len(arr)
    
    # Base Case: If the array has 1 or 0 elements, it is sorted.
    if n <= 1:
        return arr
    
    # 1. Divide
    mid = n // 2
    left_half = arr[:mid]
    right_half = arr[mid:]

    # 2. Conquer (Recursive calls)
    left_sorted = merge_sort(left_half)
    right_sorted = merge_sort(right_half)

    # 3. Combine (Merge the results)
    return merge(left_sorted, right_sorted)

# --- Example Usage ---
if __name__ == "__main__":
    data = [38, 27, 43, 3, 9, 82, 10]
    print("Original Array:", data)
    
    sorted_data = merge_sort(data)
    print("Sorted Array:", sorted_data)
