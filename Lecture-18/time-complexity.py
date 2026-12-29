# This program execution is independent on the input size 
# Time complexity: O(1) -> constant 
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
n = int(input("Enter the value of n: ")) # O(1)
total = 0 # O(1)
for i in range(1,n+1): # O(N)
    total += i # O(1)
print(f"Total: {total}") # O(1)