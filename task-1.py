def find_min_max(arr):
    if not arr:
        raise ValueError("Array cannot be empty")
    
    def _find_min_max(low, high):
        if low == high:
            return arr[low], arr[low]
        if high == low + 1:
            if arr[low] < arr[high]:
                return arr[low], arr[high]
            else:
                return arr[high], arr[low]
        mid = (low + high) // 2
        min1, max1 = _find_min_max(low, mid)
        min2, max2 = _find_min_max(mid + 1, high)
        return min(min1, min2), max(max1, max2)
    
    return _find_min_max(0, len(arr) - 1)


if __name__ == "__main__":
    test_array = [3, 1, 4, 1, 5, 9, 2, 6]
    min_val, max_val = find_min_max(test_array)
    print(f"For test array {test_array}: Minimum: {min_val}, Maximum: {max_val}")
