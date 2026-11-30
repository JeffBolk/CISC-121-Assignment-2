# Jeffrey Bolk
# 2026-11-30
# Returns the abs sum of two for a pair of indices

# AI prompt-assisted efficient model
# It was given the inefficient function and prompted to give hints
# to make it more efficient. https://chatgpt.com/share/6b0dfdc3-afc0-83ea-95ed-0210dfd41281

def min_abs_sum_of_two(arr):
    # Sort the array
    arr.sort()
    left_ptr = 0 # Set pointer to first index
    right_ptr = len(arr)-1 # Set pointer to last index
    # Set arbitrary lowest value to first+last value
    lowest_sum = abs(arr[left_ptr]+ arr[right_ptr]) 

    # Continue checking values until the pointers meet in the middle
    while (left_ptr <= right_ptr):
        # If new lowest value found
        if (abs(arr[left_ptr] + arr[right_ptr]) < lowest_sum):
            lowest_sum = abs(arr[left_ptr]+ arr[right_ptr])

        # Move pointer based on conditions
        if (arr[left_ptr] + arr[right_ptr] > 0):
            right_ptr -= 1
        elif (arr[left_ptr] + arr[right_ptr] < 0):
            left_ptr += 1
        else: # If lowest_sum == 0
            break
    return lowest_sum


# Inefficient model - Nested for loop has a time complexity of O(n^2)
def min_abs_sum_of_two_inefficient(arr):
    arr.sort()
    if (arr[0]+arr[0]<0):
        total_sum = (arr[0]+arr[0])*-1
    else:
        total_sum = (arr[0]+arr[0])
    for x in arr:
        for y in arr:
            if (x+y<0):
                some_sum = (x+y)*-1
            else:
                some_sum = (x+y)
            if(some_sum < total_sum):
                total_sum = some_sum

    return total_sum

### min_abs_sum_of_two() function testing
a = [-8, 4, 5, -10, 3]
print(min_abs_sum_of_two(a))  # expected result: 3
