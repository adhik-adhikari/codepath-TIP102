'''
Understand:
Input: A apple tree
Output: The total of values of each node

Matching: 
Binary Tree

Plan: 
1. Compare the root string with operations, +, -, *
2. perform that operation using the left node and right node
'''
def print_tree(root):
    def display(node):
        if node is None:
            return [], 0, 0, 0

        label = str(node.val)
        width = len(label)

        if node.left is None and node.right is None:
            return [label], width, 1, width // 2

        left_lines, left_width, left_height, left_middle = display(node.left)
        right_lines, right_width, right_height, right_middle = display(node.right)

        first_line = (
            " " * (left_middle + 1)
            + " " * (left_width - left_middle - 1)
            + label
            + " " * right_middle
            + " " * (right_width - right_middle)
        )

        second_line = (
            " " * left_middle
            + "/"
            + " " * (left_width - left_middle - 1 + width + right_middle)
            + "\\"
            + " " * (right_width - right_middle - 1)
        )

        if left_height < right_height:
            left_lines += [" " * left_width] * (right_height - left_height)
        elif right_height < left_height:
            right_lines += [" " * right_width] * (left_height - right_height)

        lines = [
            left_line + " " * width + right_line
            for left_line, right_line in zip(left_lines, right_lines)
        ]

        return [first_line, second_line] + lines, left_width + width + right_width, max(left_height, right_height) + 2, left_width + width // 2

    lines, *_ = display(root)
    for line in lines:
        print(line)
        
class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.val = value
        self.left = left
        self.right = right

def calculate_yield(root):
    if root.val == "+":
        return root.left.val + root.right.val
    if root.val == "-":
        root.left.val - root.right.val
    if root.val == "*":
        root.left.val * root.right.val
    if root.val == "/":
        root.left.val / root.right.val

"""
    +
  /   \
 7     5
"""
apple_tree = TreeNode("+", TreeNode(7), TreeNode(5))

print(calculate_yield(apple_tree))
print_tree(apple_tree)