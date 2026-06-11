# countEvens: Return the number of even ints in the given array.
def countEvens(nums):
    return sum(1 for n in nums if n % 2 == 0)

# bigDiff: Given an array length 1 or more of ints, return the difference between the largest and smallest values.
def bigDiff(nums):
    return max(nums) - min(nums)

# centeredAverage: Return the "centered" average of an array of ints, ignoring the largest and smallest values.
def centeredAverage(nums):
    nums.sort()
    return sum(nums[1:-1]) // (len(nums) - 2)

# sum13: Return the sum of the numbers in the array, except number 13 is unlucky and it and the next number do not count.
def sum13(nums):
    total = 0
    i = 0
    while i < len(nums):
        if nums[i] == 13:
            i += 2  # Skip 13 and the next element
        else:
            total += nums[i]
            i += 1
    return total

# sum67: Return the sum of the numbers in the array, except ignore sections of numbers starting with 6 and extending to 7.
def sum67(nums):
    total = 0
    in_section = False
    for num in nums:
        if num == 6:
            in_section = True
        if not in_section:
            total += num
        if num == 7 and in_section:
            in_section = False
    return total

# has22: Given an array of ints, return true if the array contains a 2 next to a 2 somewhere.
def has22(nums):
    for i in range(len(nums) - 1):
        if nums[i] == 2 and nums[i + 1] == 2: return True
    return False

# lucky13: Given an array of ints, return true if it contains no 1s and no 3s.
def lucky13(nums):
    return 1 not in nums and 3 not in nums

# sum28: Given an array of ints, return true if the sum of all the 2s in the array is exactly 8.
def sum28(nums):
    return sum(n for n in nums if n == 2) == 8

# more14: Given an array of ints, return true if the number of 1s is greater than the number of 4s.
def more14(nums):
    return nums.count(1) > nums.count(4)

# fizzArray: Given a number n, create and return a new int array of length n, containing the numbers 0, 1, 2, ... n-1.
def fizzArray(n):
    return list(range(n))

# only14: Return true if every element in the array is a 1 or a 4.
def only14(nums):
    return all(n == 1 or n == 4 for n in nums)

# fizzArray2: Given a number n, create and return a new string array of length n, containing strings "0", "1", "2" .. "n-1".
def fizzArray2(n):
    return [str(i) for i in range(n)]

# no14: Return true if it contains no 1s or contains no 4s.
def no14(nums):
    return 1 not in nums or 4 not in nums

# isEverywhere: Return true if the given value appears next to every element in the array.
def isEverywhere(nums, val):
    for i in range(len(nums) - 1):
        if nums[i] != val and nums[i + 1] != val: return False
    return True

# either24: Given an array of ints, return true if the array contains a 2 next to a 2 or a 4 next to a 4, but not both.
def either24(nums):
    has22 = any(nums[i] == 2 and nums[i + 1] == 2 for i in range(len(nums) - 1))
    has44 = any(nums[i] == 4 and nums[i + 1] == 4 for i in range(len(nums) - 1))
    return has22 != has44

# matchUp: Given arrays nums1 and nums2 of same length, count every pair where elements differ by 2 or less, but aren't equal.
def matchUp(nums1, nums2):
    return sum(1 for a, b in zip(nums1, nums2) if 0 < abs(a - b) <= 2)

# has77: Given an array of ints, return true if there is a 7 next to a 7, or separated by one element.
def has77(nums):
    for i in range(len(nums) - 1):
        if nums[i] == 7 and nums[i + 1] == 7: return True
        if i < len(nums) - 2 and nums[i] == 7 and nums[i + 2] == 7: return True
    return False

# has12: Return true if there is a 1 in the array with a 2 somewhere later in the array.
def has12(nums):
    if 1 not in nums: return False
    index1 = nums.index(1)
    if 2 not in nums: return False
    index2 = len(nums) - 1 - nums[::-1].index(2)  # Get the last index of 2
    return index2 > index1

# modThree: Return true if the array contains either 3 even or 3 odd values all next to each other.
def modThree(nums):
    for i in range(len(nums) - 2):
        if nums[i] % 2 == nums[i + 1] % 2 == nums[i + 2] % 2: return True
    return False

# haveThree: Return true if the value 3 appears in the array exactly 3 times, and no 3s are next to each other.
def haveThree(nums):
    count = 0
    for i in range(len(nums)):
        if nums[i] == 3:
            if (i > 0 and nums[i - 1] == 3) or (i < len(nums) - 1 and nums[i + 1] == 3):
                return False
            count += 1
    return count == 3

# twoTwo: Return true if every 2 in the array is next to another 2.
def twoTwo(nums):
    for i in range(len(nums)):
        if nums[i] == 2:
            next_to_two = False
            if i > 0 and nums[i - 1] == 2: next_to_two = True
            if i < len(nums) - 1 and nums[i + 1] == 2: next_to_two = True
            if not next_to_two: return False
    return True

# sameEnds: Return true if the group of N elements at the start and end of the array are the same.
def sameEnds(nums, length):
    if length == 0: return True
    return nums[:length] == nums[-length:]

# tripleUp: Return true if the array contains three increasing adjacent numbers like ... 4, 5, 6 ...
def tripleUp(nums):
    for i in range(len(nums) - 2):
        if nums[i + 1] == nums[i] + 1 and nums[i + 2] == nums[i] + 2: return True
    return False

# fizzArray3: Given start and end numbers, return a new array containing the sequence from start up to (but not including) end.
def fizzArray3(start, end):
    return list(range(start, end))

# shiftLeft: Return an array that is "shifted left" so {6, 2, 5, 3} becomes {2, 5, 3, 6}.
def shiftLeft(nums):
    if not nums: return nums
    return nums[1:] + [nums[0]]

# tenRun: For each multiple of 10, fill in all elements after it with that multiple until another multiple of 10 is hit.
def tenRun(nums):
    current_ten = -1
    for i in range(len(nums)):
        if nums[i] % 10 == 0:
            current_ten = nums[i]
        elif current_ten != -1:
            nums[i] = current_ten
    return nums

# pre4: Given a non-empty array of ints, return a new array containing the elements from the original array up to the first 4.
def pre4(nums):
    index4 = nums.index(4) if 4 in nums else len(nums)
    return nums[:index4]

# post4: Given a non-empty array of ints, return a new array containing the elements from the original array that come after the last 4.
def post4(nums):
    index4 = len(nums) - 1 - nums[::-1].index(4) if 4 in nums else -1
    return nums[index4 + 1:]

# notAlone: Return a version of the array where an element is replaced by the larger of its left or right neighbors if it is "alone".
def notAlone(nums, val):
    for i in range(1, len(nums) - 1):
        if nums[i] == val and nums[i - 1] != val and nums[i + 1] != val:
            nums[i] = max(nums[i - 1], nums[i + 1])
    return nums

# zeroFront: Return an array that contains the exact same numbers, but rearranged so that all the zeros are grouped at the start.
def zeroFront(nums):
    zeros = [n for n in nums if n == 0]
    non_zeros = [n for n in nums if n != 0]
    return zeros + non_zeros

# withoutTen: Return a version of the given array where all the 10s have been removed, and remaining values shifted left with trailing 0s.
def withoutTen(nums):
    filtered = [n for n in nums if n != 10]
    return filtered + [0] * (len(nums) - len(filtered))

# zeroMax: For every zero element in the array, replace it with the largest odd value to its right in the array.
def zeroMax(nums):
    for i in range(len(nums)):
        if nums[i] == 0:
            max_odd = 0
            for j in range(i + 1, len(nums)):
                if nums[j] % 2 != 0 and nums[j] > max_odd:
                    max_odd = nums[j]
            if max_odd > 0: nums[i] = max_odd
    return nums

# evenOdd: Return an array that contains the exact same numbers, but rearranged so that all the even numbers come before all the odd numbers.
def evenOdd(nums):
    evens = [n for n in nums if n % 2 == 0]
    odds = [n for n in nums if n % 2 != 0]
    return evens + odds

# fizzBuzz: This is the familiar fizzbuzz problem for an array sequence from start up to end.
def fizzBuzz(start, end):
    result = []
    for i in range(start, end):
        if i % 3 == 0 and i % 5 == 0: result.append("FizzBuzz")
        elif i % 3 == 0: result.append("Fizz")
        elif i % 5 == 0: result.append("Buzz")
        else: result.append(str(i))
    return result
