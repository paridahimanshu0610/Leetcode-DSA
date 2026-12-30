from collections import deque

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        def isSame(node1: TreeNode | None, node2: TreeNode | None):
            val1 = node1.val if node1 is not None else None
            val2 = node2.val if node2 is not None else None

            return val1 == val2

        if isSame(p, q):
            q1, q2 = deque(), deque()
            if p is not None:
                q1.append(p)
                q2.append(q)
        else:
            return False 

        while len(q1) > 0:
            m = len(q1)

            for i in range(m):
                node1, node2 = q1.popleft(), q2.popleft()
                
                if isSame(node1.left, node2.left):
                    if node1.left is not None:
                        q1.append(node1.left)
                        q2.append(node2.left)
                else:
                    return False

                if isSame(node1.right, node2.right):
                    if node1.right is not None:
                        q1.append(node1.right)
                        q2.append(node2.right)
                else:
                    return False                    

        return True