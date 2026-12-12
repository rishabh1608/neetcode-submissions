class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        j=m-1
        i= n-1
        k = m+n-1
        
        while k >= 0:
            if i < 0 or  (j >= 0 and nums1[j] >= nums2[i]):
                nums1[k] = nums1[j]
                j-=1
            elif j < 0 or (i >= 0  and nums2[i] > nums1[j]):
                nums1[k] = nums2[i]
                i-=1
            
            k-=1
        

            