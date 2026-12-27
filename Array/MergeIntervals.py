class Solution(object):
    def merge(self, intervals):
        """
        :type intervals: List[List[int]]
        :rtype: List[List[int]]
        """
        intervals = self.sort(intervals)
        if len(intervals) == 1:
            return intervals
        i = 1
        while i < len(intervals):
            if intervals[i][0] <= intervals[i-1][1]:
                intervals[i-1][1] = max(intervals[i-1][1], intervals[i][1])
                intervals.pop(i)
            else:
                i += 1
        print(intervals)
        return intervals

    def sort(self, array):
        def quickSort(array, left, right):
            if array == []:
                return []
            elif len(array) == 1:
                return array
            elif len(array) == 2:
                if array[0][0] <= array[1][0]:
                    return array
                else:
                    return [array[1]] + [array[0]]
            minArray = min(array)[0]
            maxArray = max(array)[0]
            if minArray == maxArray:
                return array
            mid = (maxArray + minArray) // 2
            for i in range(len(array)):
                if array[i][0] <= mid:
                    left += [array[i]]
                else:
                    right += [array[i]]
            return quickSort(left, [], []) + quickSort(right, [], [])
        print('this is final array:', quickSort(array, [], []))
        return quickSort(array, [], [])


# [[1, 6], [0, 5], [4, 5], [2, 3]]
# [[0, 5], [1, 6], [2, 3], [4, 5]]


# Solution().sort([[1, 3], [1, 6], [4, 5], [9, -1]])
#intervals = [[1, 3], [2, 6], [8, 10], [15, 18]]
intervals = [[4, 7], [1, 4]]
#intervals = [[1, 4], [4, 5]]
Solution().merge(intervals)
