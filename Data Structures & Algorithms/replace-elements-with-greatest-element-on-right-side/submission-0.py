class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        m = -1
        res = [-1]* len(arr)
        for i in range(len(arr)-1, -1, -1):
            if m >= arr[i]:
                res[i] = m
            else:
                res[i],m = m, arr[i]

        return res