class Solution:
    def countSmaller(self, arr: list[int]) -> list[int]:
        n = len(arr)
        counts = [0] * n
        indexed_arr = list(enumerate(arr))
        def merge_sort(sub):
            if len(sub) <= 1:
                return sub

            mid = len(sub) // 2
            left = merge_sort(sub[:mid])
            right = merge_sort(sub[mid:])

            merged = []
            i = j = 0

            while i < len(left) and j < len(right):
                if left[i][1] > right[j][1]:
                    counts[left[i][0]] += len(right) - j
                    merged.append(left[i])
                    i += 1
                else:
                    merged.append(right[j])
                    j += 1

            merged.extend(left[i:])
            merged.extend(right[j:])
            return merged
        merge_sort(indexed_arr)
        return counts