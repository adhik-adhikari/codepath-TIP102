'''
Understand

Plan 

Implement
1. 

'''

# def is_valid_post_format(posts):
#     stack = []

#     dict = { "(": ")", "[": "]", '{' : '}'}

#     if len(posts) % 2 == 1 or len(posts) == 0:
#         return False
#     else:
#         for s in posts:
#             if s in dict.keys():
#                 stack.append(s)
#             elif s in dict.values():
#                 if stack[len(stack) - 1] == "(" and s == ")":
#                     stack.pop()
#                 elif stack[len(stack) - 1] == "[" and s == "]":
#                     stack.pop()
#                 elif stack[len(stack) - 1] == "{" and s == "}":
#                     stack.pop()   
                
#     return len(stack) == 0

# print(is_valid_post_format("()"))
# print(is_valid_post_format("()[]{}")) 
# print(is_valid_post_format("(]"))