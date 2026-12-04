import heapq
from typing import List


class Solution:

  def findKthLargest(self, nums: List[int], k: int) -> int:
    # Maintain a min-heap of size k containing the k largest elements seen so far
    min_heap = nums[:k]
    heapq.heapify(min_heap)

    for num in nums[k:]:
      if num > min_heap[0]:
        heapq.heapreplace(min_heap, num)  # pops smallest and pushes num

    # The root (index 0) is the smallest among the k largest -> the kth largest overall
    return min_heap[0]