class Solution:
    def findKthNumber(self, m: int, n: int, k: int) -> int:
        def count_less_or_equal(x: int) -> int:
            count = 0
            for i in range(1, m + 1):
                count += min(n, x // i)
            return count

        low, high = 1, m * n
        ans = high

        while low <= high:
            mid = (low + high) // 2
            if count_less_or_equal(mid) >= k:
                ans = mid
                high = mid - 1
            else:
                low = mid + 1

        return ans