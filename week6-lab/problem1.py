""""
Problem 1

Understand
Input, array of strings: suits
Output: int: num of suits

implement iteratively and recursively

Plan
Iterative: 
    keep count var
    iterate till end of list 
    incirment count
    return count

recursive:
    remove an element from the array
    return count suits + 1
    base case:
        return 0, if list is empty

        
    2
first call [1,2, 3] + 1 = 3

    1
second call [1,2] + 1 = 2

    0
(third call [1]) + 1 = 1

fourth call [] return 0

"""

def count_suits_recursive(suits):
    if not suits:
        return 0
    suits.pop()
    return count_suits_recursive(suits) + 1

def count_suits_iterative(suits):
    count: int = 0
    for suit in suits:
        count+=1
    return count



print(count_suits_iterative(["Mark I", "Mark II", "Mark III"]))
print(count_suits_recursive(["Mark I", "Mark II", "Mark III"]))

