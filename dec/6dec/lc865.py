class Solution:
    def subtreeWithAllDeepest(self, root: TreeNode | None) -> TreeNode | None:
        mdepth = -1
        ans = None
        def traverse(root,depth):
            nonlocal mdepth,ans
            if root == None:
                return 0
            if root.left == None and root.right == None:
                mdepth = max(mdepth,depth)
                if depth == mdepth:
                    ans = root
                return depth
            l = traverse(root.left,depth+1)
            r = traverse(root.right,depth+1)
            if l == r and l == mdepth:
                ans = root
            return max(l,r)
        traverse(root,0)
        return ans