def max_subarray(arr):
    max_sum = arr[0]
    current_sum = arr[0]
    start = end = temp_start = 0

    for i in range(1, len(arr)):
        if arr[i] > current_sum + arr[i]:
            current_sum = arr[i]
            temp_start = i
        else:
            current_sum += arr[i]

        if current_sum > max_sum:
            max_sum = current_sum
            start = temp_start
            end = i

    return max_sum, start, end

nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
total_sum, start_idx, end_idx = max_subarray(nums)

print(f"Максимальная сумма: {total_sum}")
print(f"Подмассив: {nums[start_idx : end_idx + 1]}")
print(f"Индексы: с {start_idx} по {end_idx}")