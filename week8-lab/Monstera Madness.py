'''
Understand: 
    Input: Root of the binary tree, where each node is no.of splits in the leaf
    Output: No. of leaves which have odd no. of splits
    
Planning:
    1. create a binary tree traversal function(inorder)
    2. compare each node's value if it is odd or even
    3. If odd, increment the counter by 1. 

'''
from collections import deque
class TreeNode():
     def __init__(self, value, left=None, right=None):
         self.val = value
         self.left = left
         self.right = right

def print_tree(root):
    if not root:
        return "Empty"
    result = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        if node:
            result.append(node.val)
            queue.append(node.left)
            queue.append(node.right)
        else:
            result.append(None)
    while result and result[-1] is None:
        result.pop()
    print(result)

def build_tree(values):
  if not values:
      return None

  def get_key_value(item):
      if isinstance(item, tuple):
          return item[0], item[1]
      else:
          return None, item

  key, value = get_key_value(values[0])
  root = TreeNode(value, key)
  queue = deque([root])
  index = 1

  while queue:
      node = queue.popleft()
      if index < len(values) and values[index] is not None:
          left_key, left_value = get_key_value(values[index])
          node.left = TreeNode(left_value, left_key)
          queue.append(node.left)
      index += 1
      if index < len(values) and values[index] is not None:
          right_key, right_value = get_key_value(values[index])
          node.right = TreeNode(right_value, right_key)
          queue.append(node.right)
      index += 1

  return root

def count_odd_splits(root):
    if root is None:
        return 0

    if root.val % 2 == 1:
        return count_odd_splits(root.left) + count_odd_splits(root.right) + 1

    return count_odd_splits(root.left) + count_odd_splits(root.right)   

"""
      2
     / \
    /   \
   3     5
  / \     \
 6   7     12
"""

# Using build_tree() function included at top of page
values = [2, 3, 5, 6, 7, None, 12, 13]
monstera = build_tree(values)

print(count_odd_splits(monstera))
print(count_odd_splits(None))