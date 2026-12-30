# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxPathSum(self, root: TreeNode | None) -> int:
        self.res = -float("inf")

        def maxDepthSum(node):
            if node is None:
                return 0

            leftSum = maxDepthSum(node.left)
            rightSum = maxDepthSum(node.right)

            total = node.val
            if leftSum > 0:
                total += leftSum
            if rightSum > 0:
                total += rightSum

            self.res = max(self.res, total)

            return node.val + max(leftSum, rightSum, 0)

        maxDepthSum(root)
        return self.res