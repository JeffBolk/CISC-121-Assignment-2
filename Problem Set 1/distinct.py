# Jeffrey Bolk
# 2026-11-30
# Returns the number of distinct values in an array

# A less efficient method would be to use a nested for loop
# For each element, run a for loop to check if that element 
# has been counted before. Python has a built-in 
# function called set() that does this efficiently
# No AI was used in this solution

def distinct(arr=[]):
    # The set function returns a list of unique elements in the array
    # len function returns the length of the array
    return len(set(arr)) 

### distinct() function testing
# 3 unique elements, return 3
a = [2,1,1,2,3,1]
print(distinct(a))