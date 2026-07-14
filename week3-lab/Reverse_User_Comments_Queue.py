'''

Understand
list()

Plan
1. comments

Implement


'''
from collections import deque

def reverse_comments_queue(comments):
    stack = []
    for i in range(len(comments)):
        stack.append(comments.pop())

    return stack

print(reverse_comments_queue(["Great post!", "Love it!", "Thanks for sharing."]))

print(reverse_comments_queue(["First!", "Interesting read.", "Well written."]))