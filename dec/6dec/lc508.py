from collections import defaultdict

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def findFrequentTreeSum(self, root: TreeNode | None) -> list[int]:
        dct = defaultdict(int)
        dct[0] = 0
        def traverse(root):
            if root == None:
                return 0
            l = traverse(root.left)
            r = traverse(root.right)
            dct[root.val+l+r] += 1
            return root.val+l+r
        traverse(root)
        a = 0
        ans = []
        for i in dct:
            if dct[a] < dct[i]:
                a = i
                ans = [i]
            elif dct[a] == dct[i]:
                a = i
                ans.append(i)
        return ans