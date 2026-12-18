class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        def binsearch(arr: List) -> bool:
            l=0
            n = len(arr)
            r = n-1

            while l<=r:
                m = l+ (r-l)//2
                if arr[m] > target:
                    r = m-1
                elif arr[m] < target:
                    l = m+1
                else:
                    return True
            
            return False
        
        l = 0
        m = len(matrix)
        r = m-1
        
        while l<=r:
            mid = l+ (r-l) // 2
            valH = matrix[mid][-1]
            valL = matrix[mid][0]

            if valH < target:
                l = mid+1
            elif valL > target:
                r = mid-1
            else: 
                return binsearch(matrix[mid])
        
        return False