class Solution(object):
    def relativeSortArray(self, arr1, arr2):

        order = {}

        for i, num in enumerate(arr2):
            order[num] = i

        arr1.sort(key=lambda x: (0, order[x]) if x in order else (1, x))

        return arr1