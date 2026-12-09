class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        ans = []
        def traverse(i,lst):
            nonlocal ans
            if i == len(nums):
                ans.append(lst.copy())
                return 
            lst.append(nums[i])
            traverse(i+1,lst)
            lst.pop()
            traverse(i+1,lst)
        traverse(0,[])
        return ans