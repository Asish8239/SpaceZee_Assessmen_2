import sys
# Define infinity for boundary checks
INT_MIN = -sys.maxsize
INT_MAX = sys.maxsize

def findMedianSortedArrays(nums1: list[int], nums2: list[int]) -> float:
    # Always ensure nums1 is the shorter array for O(log(min(m, n))) complexity
    if len(nums1) > len(nums2):
        return findMedianSortedArrays(nums2, nums1)

    m, n = len(nums1), len(nums2)
    low, high = 0, m
    # half_len is the required size of the left partition
    half_len = (m + n + 1) // 2

    while low <= high:
        # i is the number of elements taken from nums1 for the left partition (0 to m)
        i = (low + high) // 2
        # j is the number of elements taken from nums2
        j = half_len - i

        # Define the four boundary elements for the split
        
        # L1: max element on the left of nums1 cut. If i=0, use -INF.
        L1 = nums1[i - 1] if i > 0 else INT_MIN
        # R1: min element on the right of nums1 cut. If i=m, use +INF.
        R1 = nums1[i] if i < m else INT_MAX

        # L2: max element on the left of nums2 cut. If j=0, use -INF.
        L2 = nums2[j - 1] if j > 0 else INT_MIN
        # R2: min element on the right of nums2 cut. If j=n, use +INF.
        R2 = nums2[j] if j < n else INT_MAX

        # Case 1: Perfect Partition Found (L <= R)
        if L1 <= R2 and L2 <= R1:
            # If total length is odd, the median is the largest element on the left
            if (m + n) % 2 == 1:
                return float(max(L1, L2))
            # If total length is even, the median is the average of the two middle elements
            else:
                max_of_left = max(L1, L2)
                min_of_right = min(R1, R2)
                return (max_of_left + min_of_right) / 2.0

        # Case 2: L1 is too large (Partition 'i' is too far right in nums1)
        elif L1 > R2:
            high = i - 1
            
        # Case 3: L2 is too large (Partition 'i' is too far left in nums1)
        else: # L2 > R1
            low = i + 1

    # Should not be reached for valid inputs
    return 0.0

# Example from the problem description:
nums1 = [1, 3]
nums2 = [2]
output = findMedianSortedArrays(nums1, nums2)
print(f"Input: nums1 = {nums1}, nums2 = {nums2}")
print(f"Output: {output}") # Output: 2.0