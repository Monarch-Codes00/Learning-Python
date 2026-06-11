# maxSpan: Return the largest span found (number of elements between leftmost and rightmost appearances inclusive).
def maxSpan(nums):
    max_span = 0
    # Use a dictionary to track the first time we see a number for an O(n) approach
    first_occurrences = {}
    for i, num in enumerate(nums):
        if num not in first_occurrences:
            first_occurrences[num] = i
        span = i - first_occurrences[num] + 1
        if span > max_span:
            max_span = span
    return max_span

# fix34: Rearrange the array so every 3 is followed immediately by a 4. Do not move the 3s, but every other element can move.
def fix34(nums):
    for i in range(len(nums)):
        if nums[i] == 3:
            for j in range(len(nums)):
                if nums[j] == 4 and (j == 0 or nums[j - 1] != 3):
                    # Swap the next element after 3 with the found 4
                    nums[i + 1], nums[j] = nums[j], nums[i + 1]
                    break
    return nums

# fix45: Rearrange the array so every 4 is followed immediately by a 5. Do not move the 4s, but every other element can move.
def fix45(nums):
    for i in range(len(nums)):
        if nums[i] == 4:
            for j in range(len(nums)):
                if nums[j] == 5 and (j == 0 or nums[j - 1] != 4):
                    nums[i + 1], nums[j] = nums[j], nums[i + 1]
                    break
    return nums

# canBalance: Return true if there is a place to split the input array so that the sum on one side is equal to the sum on the other.
def canBalance(nums):
    total_sum = sum(nums)
    left_sum = 0
    for num in nums:
        left_sum += num
        total_sum -= num
        if left_sum == total_sum: return True
    return False

# linearIn: Return true if all of the elements in the inner array appear in the outer array. Both arrays are sorted in increasing order.
def linearIn(outer, inner):
    o_idx = 0
    i_idx = 0
    while o_idx < len(outer) and i_idx < len(inner):
        if outer[o_idx] == inner[i_idx]:
            i_idx += 1
        elif outer[o_idx] > inner[i_idx]:
            return False
        o_idx += 1
    return i_idx == len(inner)

# squareUp: Given n>=0, create an array length n*n with the following pattern: n=3 yielding {0,0,1,  0,2,1,  3,2,1}.
def squareUp(n):
    result = [0] * (n * n)
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            result[i * n - j] = j
    return result

# seriesUp: Given n>=0, create an array with the pattern {1,  1, 2,  1, 2, 3,  ... 1, 2, ... n}.
def seriesUp(n):
    result = []
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            result.append(j)
    return result

# maxMirror: Given an array, look for the largest contiguous section of values that appears mirroring backwards somewhere else.
def maxMirror(nums):
    max_len = 0
    length = len(nums)
    for i in range(length):
        for j in range(length - 1, -1, -1):
            count = 0
            temp_i = i
            temp_j = j
            while temp_i < length and temp_j >= 0 and nums[temp_i] == nums[temp_j]:
                count += 1
                temp_i += 1
                temp_j -= 1
            max_len = max(max_len, count)
    return max_len

# countClumps: Return the number of "clumps" in the given array. A clump is a series of 2 or more adjacent elements of the same value.
def countClumps(nums):
    clumps = 0
    in_clump = False
    for i in range(len(nums) - 1):
        if nums[i] == nums[i + 1]:
            if not in_clump:
                clumps += 1
                in_clump = True
        else:
            in_clump = False
    return clumps
