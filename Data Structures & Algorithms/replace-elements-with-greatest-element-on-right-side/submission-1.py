class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        m = -1

        for i in range(len(arr)-1, -1, -1):
            if m >= arr[i]:
                arr[i] = m
            else:
                arr[i],m = m, arr[i]

        return arr