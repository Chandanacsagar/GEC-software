def find_largest_subsequence_divisible_by_5(arr):
    n = len(arr)
    max_length = 0
    max_subsequence = []
    for i in range(n):
        current_sum = 0
        current_subsequence = []
        for j in range(i, n):
            current_sum += arr[j]
            current_subsequence.append(arr[j])
            
            if current_sum % 5 == 0:
                if len(current_subsequence) > max_length:
                    max_length = len(current_subsequence)
                    max_subsequence = current_subsequence[:]
    return max_subsequence
arr = [3, 1, 4, 2, 5]  
result = find_largest_subsequence_divisible_by_5(arr)
print("Largest subsequence divisible by 5:", result)
# i learned this concept during my first job applying 
