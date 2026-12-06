class Solution:
    def lengthLongestPath(self, input: str) -> int:
        input = input.split('\n')
        ans = 0
        st = [0]
        ast = [0]
        for i in input:
            n = i.count('\t')
            while n < st[-1]:
                st.pop()
                ast.pop()
            st.append(n+1)
            ast.append(len(i)+ast[-1]-n+1)
            if '.' in i:
                ans = max(ans,ast[-1]-1)
        return ans