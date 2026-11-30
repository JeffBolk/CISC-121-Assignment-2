# Jeffrey Bolk
# 2026-11-30
# Determines if values in array are triangular

# No AI was used in this solution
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


### triangle() function testing
a = [10,2,5,1,8,20]
print(triangle(a)) # expected result: 1

