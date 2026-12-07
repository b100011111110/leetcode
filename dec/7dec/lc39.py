class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        ans = set()
        def traverse(candidates,target,lst,l):
            if target < 0:
                return
            if target == 0:
                ans.add(tuple(lst))
            for i in range(l,len(candidates)):
                target -= candidates[i]
                lst.append(candidates[i])
                traverse(candidates,target,lst,i)
                lst.pop()
                target += candidates[i]
        traverse(candidates,target,[],0)
        return list(ans)