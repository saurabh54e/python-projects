def find_second_largest(numbers):
    if len(numbers) < 2:
        return None  # Not enough elements

    first = second = float('-inf')
    for num in numbers:
        if num > first:
            second = first
            first = num
        elif first > num > second:
            second = num

    return second if second != float('-inf') else None

# Taking input from user
numbers = list(map(int, input("Enter numbers separated by space: ").split()))
second_largest = find_second_largest(numbers)

if second_largest is not None:
    print("Second largest number is:", second_largest)
else:
    print("No second largest number found.")
