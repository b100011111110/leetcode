class Solution:
    def largestValues(self, root: TreeNode | None) -> list[int]:
        if root == None:
            return []
        ans = []
        que = [root]
        while que != []:
            nque = []
            mx = -9999999999999999999
            for i in que:
                if i.val > mx:
                    mx = i.val
                if i.left:
                    nque.append(i.left)
                if i.right:
                    nque.append(i.right)
            que = nque
            ans.append(mx)
        return ans