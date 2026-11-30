# Jeffrey Bolk
# 2026-11-30
# Problem Sets 1-5

def distinct(arr=[]):
    # The set function returns a list of unique elements in the array
    # len function returns the length of the array
    return len(set(arr)) 

def max_product_of_three(arr):
    # Sort array
    arr.sort()

    # Check for large negative numbers
    if (arr[0]*arr[1]*arr[len(arr)-1] > 
        arr[len(arr)-1]*arr[len(arr)-2]*arr[len(arr)-3]):

        # The maximum triplet is the largest number, and two most negative 
        # numbers
        return arr[0]*arr[1]*arr[len(arr)-1]
    
    # The maximum triplet is the 3 largest numbers
    return arr[len(arr)-1]*arr[len(arr)-2]*arr[len(arr)-3]


# Inefficient model O(n^3) - Starting version
def max_product_of_three_inefficient(arr):
    max = 0
    # 3 for loops nested to calculate every combination of numbers
    for x in range(len(arr)):
        for y in range(len(arr)):
            if (y != x):
                for z in range(len(arr)):
                    if (z != x and z != y):
                        if(arr[x]*arr[y]*arr[z]>max):
                            max = arr[x]*arr[y]*arr[z]
    return max

def triangle(arr=[]):
    # Sort array
    arr.sort()

    # a + b > c will always be false if all values are <= 0
    # Array must be at least 3 elements in length for the condition 
    # to be satisfied
    if(len(arr)>2 and arr[len(arr)-1] > 0): 
        for x in range(len(arr)-2):

            # In a sorted array, a + b > c is the only condition that is needed
            if (arr[x] + arr[x+1] > arr[x+2]):
                return 1
    return 0

def abs_distinct(arr=[]):
    for x in range(len(arr)):
        # Convert negative number to positive
        if(arr[x]<0):
            arr[x]=abs(arr[x])
    # This is the same solution as problem set 1
    return (len(set(arr)))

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