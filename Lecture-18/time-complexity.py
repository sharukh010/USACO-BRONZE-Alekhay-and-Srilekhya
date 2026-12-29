# This program execution is independent on the input size 
# Time complexity: O(1) -> constant 
# Space complexity: O(1) -> constant 
# number = int(input("Enter a number: "))
# total = (number * (number + 1 ))/2 
# print(f"Total: {total}")
"""
ex: 
1) Imagine you are sending a message with 1 line 
- how much time will it take to send the message? in milli seconds 
2) Imagine you are sending a message with 1000 lines 
- how much time will it take to send the message? in milli seconds 
3) 1MB file - in milli seconds 
4) 1GB file - it will take longer 
5) 10GB file - it will take minutes or hours 
"""

# Time complexity: O(N)
# Space complexity: O(1)
# n = int(input("Enter the value of n: ")) # O(1)
# total = 0 # O(1)
# for i in range(1,n+1): # O(N)
#     total += i # O(1)
# print(f"Total: {total}") # O(1)


# Time complexity: O(N^2)
# Space complexity: O(N^2)
# nums = [[1,2,3],[4,5,6],[7,8,9]]
# # rows = 3 
# # cols = 3 
# # O(N) * O(N) = O(N^2)
# for row in nums: # O(N)
#     for col in row: # O(N)
#         print(col,end=" ")
#     print()

# Time complexity: O(log n)
# we will get log n time complexity when we are dividing 
n = int(input("Enter the value of n: "))
"""
2 - 1 ()
10 - 3 
100 - 6 
1000 - 9

base ^ power = value 

base ^ power -> exponent 

power = log(exponent)
"""
# Time complexity: log(n)
while n > 1: 
    n = n // 2 
    print(n)