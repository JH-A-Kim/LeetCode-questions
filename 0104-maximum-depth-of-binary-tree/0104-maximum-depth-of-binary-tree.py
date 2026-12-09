# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        # we go to the floor and then recursively iterate back up taking the max value or whatever is larger at each step
        if not root:
            return 0

        return 1+max(self.maxDepth(root.left), self.maxDepth(root.right))
        