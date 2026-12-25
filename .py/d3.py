def second_largest(nums):
        best = nums[0]
        s = None
        for i in nums:
            if best < i:
                best = i
        for i in nums:
            if i != best and (s is None or i > s):
                s = i
        return s
print(second_largest([3, 1, 4, 1, 5, 9, 2]))
print(second_largest([5, 5, 3]))
print(second_largest([7]))
print(second_largest([4, 4]))
print(second_largest([9, 5, 5]))
print(second_largest([3, 0]))
print(second_largest([-1, -2]))
print(second_largest([1,2]))