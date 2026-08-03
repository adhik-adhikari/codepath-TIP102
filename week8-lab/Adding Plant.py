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

def add_plant(collection, name):
    if collection is None:
        return TreeNode(name)

    if name < collection.val: # go left subtree
        collection.left = add_plant(collection.left, name)
    else: # go right
        collection.right = add_plant(collection.right, name)
    # helper_function(collection,name)
    return collection

def helper_function(collection:TreeNode,name):
    if collection is None:
        return 

    if collection.val == name:
        collection.right = TreeNode(name)

    if name < collection.val:
        if collection.left is None:
          collection.left = TreeNode(name)
          return
        helper_function(collection.left,name)

    elif name > collection.val:
        if collection.right is None:
            collection.right = TreeNode(name)
            return
        helper_function(collection.right,name)
    
    
"""
            Money Tree
        /              \
Fiddle Leaf Fig    Snake Plant
"""

# Using build_tree() function at the top of page
values = ["Money Tree", "Fiddle Leaf Fig", "Snake Plant"]
collection = build_tree(values)

# Using print_tree() function at the top of page
print_tree(collection)
print_tree(add_plant(collection, "Snake Plant"))

# U - Understand the problem
         # I: Inputs - root node 'collection', houseplant 'name'
         # O: Outputs - root
         # E: Edge Cases - if new_node has the same name as an existing node, add it to the right subtree

#M - Match (have you seen this problem before?)

# P - Plan your approach (written plan or pseudo code)

# I - Implement 

# R - Review (test run the code)

# E - Evaluate (time and space complexity?)