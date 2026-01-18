def find_min_max(arr):
    if not arr:
        raise ValueError("Масив не може бути порожнім")
    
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


def test_find_min_max():
    test1 = [3, 1, 4, 1, 5, 9, 2, 6]
    min_val, max_val = find_min_max(test1)
    print(f"Тест 1 (звичайний масив): Масив {test1} -> Мінімум: {min_val}, Максимум: {max_val}")
    assert min_val == 1 and max_val == 9

    test2 = [42]
    min_val, max_val = find_min_max(test2)
    print(f"Тест 2 (один елемент): Масив {test2} -> Мінімум: {min_val}, Максимум: {max_val}")
    assert min_val == 42 and max_val == 42

    test3 = [7, 3]
    min_val, max_val = find_min_max(test3)
    print(f"Тест 3 (два елементи): Масив {test3} -> Мінімум: {min_val}, Максимум: {max_val}")
    assert min_val == 3 and max_val == 7

    test4 = [-5, -1, -10, 0]
    min_val, max_val = find_min_max(test4)
    print(f"Тест 4 (від'ємні числа): Масив {test4} -> Мінімум: {min_val}, Максимум: {max_val}")
    assert min_val == -10 and max_val == 0

    try:
        find_min_max([])
        print("Тест 5 (порожній масив): Помилка не була викликана!")
        assert False
    except ValueError as e:
        print(f"Тест 5 (порожній масив): Правильно викликано помилку: {e}")

    print("Всі тести пройдено успішно!")


if __name__ == "__main__":
    test_find_min_max()
