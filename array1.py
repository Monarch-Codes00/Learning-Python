# firstLast6: Return true if 6 appears as either the first or last element in the array.
def firstLast6(nums):
    return nums[0] == 6 or nums[-1] == 6

# sameFirstLast: Return true if the array is length 1 or more, and the first element and last element are equal.
def sameFirstLast(nums):
    return len(nums) >= 1 and nums[0] == nums[-1]

# makePi: Return an int array length 3 containing the first 3 digits of pi, {3, 1, 4}.
def makePi():
    return [3, 1, 4]

# commonEnd: Return true if two arrays of ints have the same first element or the same last element.
def commonEnd(a, b):
    return a[0] == b[0] or a[-1] == b[-1]

# sum3: Return the sum of all elements in an array of ints length 3.
def sum3(nums):
    return sum(nums)

# rotateLeft3: Given an array of ints length 3, return an array with the elements "rotated left".
def rotateLeft3(nums):
    return [nums[1], nums[2], nums[0]]

# reverse3: Given an array of ints length 3, return a new array with the elements in reverse order.
def reverse3(nums):
    return [nums[2], nums[1], nums[0]]

# maxEnd3: Given an array of ints length 3, figure out which is larger between first/last, and set all elements to that value.
def maxEnd3(nums):
    max_val = max(nums[0], nums[2])
    return [max_val, max_val, max_val]

# sum2: Return the sum of the first 2 elements in the array. If length is less than 2, sum up elements that exist.
def sum2(nums):
    return sum(nums[:2])

# middleWay: Given 2 int arrays, a and b, each length 3, return a new array length 2 containing their middle elements.
def middleWay(a, b):
    return [a[1], b[1]]

# makeEnds: Given an int array, return a new array length 2 containing the first and last elements from the original.
def makeEnds(nums):
    return [nums[0], nums[-1]]

# has23: Given an int array length 2, return true if it contains a 2 or a 3.
def has23(nums):
    return 2 in nums or 3 in nums

# no23: Given an int array length 2, return true if it does not contain a 2 or a 3.
def no23(nums):
    return 2 not in nums and 3 not in nums

# makeLast: Given an int array, return a new array with double the length where its last element is the same as the original.
def makeLast(nums):
    result = [0] * (len(nums) * 2)
    result[-1] = nums[-1]
    return result

# double23: Given an int array, return true if the array contains 2 twice, or 3 twice.
def double23(nums):
    return nums.count(2) == 2 or nums.count(3) == 2

# fix23: Given an int array length 3, if there is a 2 in the array immediately followed by a 3, set the 3 element to 0.
def fix23(nums):
    if nums[0] == 2 and nums[1] == 3: nums[1] = 0
    if nums[1] == 2 and nums[2] == 3: nums[2] = 0
    return nums

# start1: Given 2 int arrays of any length, return how many of the arrays have 1 as their first element.
def start1(a, b):
    count = 0
    if a and a[0] == 1: count += 1
    if b and b[0] == 1: count += 1
    return count

# biggerTwo: Given 2 int arrays, each length 2, consider the sum of the values. Return the array which has the largest sum.
def biggerTwo(a, b):
    return b if sum(b) > sum(a) else a

# makeMiddle: Given an array of even length, return a new array length 2 containing the middle two elements.
def makeMiddle(nums):
    mid = len(nums) // 2
    return [nums[mid - 1], nums[mid]]

# plusTwo: Given 2 int arrays, each length 2, return a new array length 4 containing all their elements.
def plusTwo(a, b):
    return a + b

# swapEnds: Given an array of ints, swap the first and last elements. Return the modified array.
def swapEnds(nums):
    if len(nums) > 0:
        nums[0], nums[-1] = nums[-1], nums[0]
    return nums

# midThree: Given an array of ints of odd length, return a new array length 3 containing the middle elements.
def midThree(nums):
    mid = len(nums) // 2
    return nums[mid - 1:mid + 2]

# maxTriple: Given an array of ints of odd length, look at the first, last, and middle values and return the largest.
def maxTriple(nums):
    return max(nums[0], nums[len(nums) // 2], nums[-1])

# frontPiece: Given an int array of any length, return a new array of its first 2 elements.
def frontPiece(nums):
    return nums[:2]

# unlucky1: Return true if the array contains a 1 followed by a 3 at index 0, 1, or next-to-last index.
def unlucky1(nums):
    if len(nums) >= 2 and nums[0] == 1 and nums[1] == 3: return True
    if len(nums) >= 3 and nums[1] == 1 and nums[2] == 3: return True
    if len(nums) >= 2 and nums[-2] == 1 and nums[-1] == 3: return True
    return False

# make2: Given 2 arrays, a and b, return a new array of length 2 containing as many elements as possible from a, followed by b.
def make2(a, b):
    return (a + b)[:2]

# front11: Given 2 int arrays, a and b, of any length, return a new array containing their first elements if they exist.
def front11(a, b):
    result = []
    if a: result.append(a[0])
    if b: result.append(b[0])
    return result
