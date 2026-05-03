def find_min_max(arr):
    # 1. Валідація
    # Якщо масив порожній або взагалі не існує, виходимо негайно
    if arr is None or len(arr) == 0:
        print("Попередження: Масив порожній або None")
        return None

    n = len(arr)

    # 2. Базові випадки
    
    # Якщо залишився 1 елемент
    if n == 1:
        return (arr[0], arr[0])

    # Якщо залишилося 2 елементи 
    if n == 2:
        if arr[0] < arr[1]:
            return (arr[0], arr[1])
        else:
            return (arr[1], arr[0])

    # 3. Рекурсивний поділ (Розділяй і володарюй)
    # Знаходимо середину масиву
    mid = n // 2
    
    # Викликаємо цю ж функцію для лівої та правої частин
    left_min, left_max = find_min_max(arr[:mid])
    right_min, right_max = find_min_max(arr[mid:])

    # 4. Збирання результату
    final_min = left_min if left_min < right_min else right_min
    final_max = left_max if left_max > right_max else right_max

    return (final_min, final_max)

# Приклад використання:
numbers = [3, 0, 9, 4, 13, 12, 5, -2, 8, -7]
result = find_min_max(numbers)

if result:
    print(f"Мінімум: {result[0]}, Максимум: {result[1]}")