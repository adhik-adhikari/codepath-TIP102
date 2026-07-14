'''
Understand

Plan

Implement

'''

def is_symmetrical_title(comments):
    new_string = comments.lower().replace(" ", "")


    left_pointer = 0
    right_pointer = len(new_string) - 1
    while left_pointer <= right_pointer:
        if new_string[left_pointer] == new_string[right_pointer]:
            left_pointer += 1
            right_pointer -= 1
        else:
            return False
    return True

print(is_symmetrical_title("A Santa at NASA"))
print(is_symmetrical_title("Social Media")) 