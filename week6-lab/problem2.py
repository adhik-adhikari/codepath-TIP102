""""
Problem 2

Understand
Input: list of stones
Output: sum of power of each stone in the list

Plan:
    base case: 
        if stack is empty, return 0
    pop the stack recursively adding up the popped value as returns

        8
first call [5, 1, 2, 3] + 3 = 11

    6
second call [5, 1, 2] + 2 = 8

    5
third call [5, 1] + 1 = 6

      0
fourth call [5] + 5  = 5

fifth call [] return 0


[5,10,15,20,25,30]

first call [5,10,15,20,25,30] + 30 = 105
power = 30

second call [5,10,15,20,25] + 25 = 75
power = 25

third call [5,10,15,20] + 20 = 50
power = 20

fourth call [5, 10, 15] + 15 = 30
power = 15

fith call[5, 10] + 10 = 15
power = 10

    0
(sixth call[5]) + 5 = 5
power = 5

seventh call [] 
return 0 

"""
def sum_stones(stones):
    
    if not stones:
        return 0

    power = stones[-1]
    stones.pop()
    return sum_stones(stones) + power

print(sum_stones([5, 10, 15, 20, 25, 30]))
print(sum_stones([12, 8, 22, 16, 10]))




