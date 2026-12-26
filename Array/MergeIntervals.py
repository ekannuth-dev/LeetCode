class Solution(object):
    def merge(self, intervals):
        """
        :type intervals: List[List[int]]
        :rtype: List[List[int]]
        """
		# sort the array based on the first value

		#how can I sort a standard array





def sort(array):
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
	print('this is final array:', quickSort (array, [], []))
	return quickSort (array, [],[])


# sort([[1,3], [1,6],[4,5],[9,-1]])
sort([[1,6], [0,5], [4,5], [2,3]])