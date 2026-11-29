# Jeffrey Bolk
# 2026-11-30
# Calculates maximum triplet product

# The inefficient model of this function was passed into a LLM
# It was only prompted to give hits on how to improve. Sorting
# the array was always an option but I though there may have been
# other methods. However, this was the solution it hinted towards

# Efficient model - Direction-assisted by LLM prompt O(n log n)
# https://chatgpt.com/share/6b0ca0ba-76e0-83e9-b94e-f197fd7a85c2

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

### max_product_of_three() function testing
a = [-3,1,2,-2,5,6]
print(max_product_of_three(a)) # expected result: 60

