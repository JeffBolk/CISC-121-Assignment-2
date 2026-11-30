# Jeffrey Bolk
# 2026-11-30
# Returns the number of distinct absolute values in an array

# See Problem Set 1 for notes on distinct() solution
# No AI was used in this solution

def abs_distinct(arr=[]):
    for x in range(len(arr)):
        # Convert negative number to positive
        if(arr[x]<0):
            arr[x]=abs(arr[x])
    # This is the same solution as problem set 1
    return (len(set(arr)))


### abs_distinct() function testing
# 5 unique absolute elements, return 5
a = [-5,-3,-1,0,3,6]
print(abs_distinct(a))
