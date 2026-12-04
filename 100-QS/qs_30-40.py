# Q-31 -: Spiral Matrix
# Without using built-in keyword
# def spiralOrder(matrix):
#     result = []

#     top = 0
#     bottom = len(matrix) - 1
#     left = 0
#     right = len(matrix[0]) - 1

#     while top <= bottom and left <= right:

#         for i in range(left, right + 1):
#             result.append(matrix[top][i])
#         top += 1

#         for i in range(top, bottom + 1):
#             result.append(matrix[i][right])
#         right -= 1

#         if top <= bottom:
#             for i in range(right, left - 1, -1):
#                 result.append(matrix[bottom][i])
#             bottom -= 1

#         if left < right:
#             for i in range(bottom, top - 1, -1):
#                 result.append(matrix[i][left])
#             left += 1

#     return result

# rows = int(input("Enter number of rows: "))
# cols = int(input("Enter number of columns: "))

# matrix = []

# print("Enter matrix elements row by row:")

# for i in range(rows):
#     row = list(map(int, input().split()))
#     matrix.append(row)

# result = spiralOrder(matrix)

# print("Spiral order:", result)



# Using built-in keyword
# def spiralOrder(matrix):
#     result = []

#     while matrix:
#         result += matrix.pop(0)

#         if matrix and matrix[0]:
#             for row in matrix:
#                 result.append(row.pop())

#         if matrix:
#             result += matrix.pop()[::-1]

#         if matrix and matrix[0]:
#             for row in matrix[::-1]:
#                 result.append(row.pop(0))

#     return result

# rows = int(input("Enter number of rows: "))
# cols = int(input("Enter number of columns: "))

# matrix = []

# print("Enter matrix elements row by row:")

# for i in range(rows):
#     row = list(map(int, input().split()))
#     matrix.append(row)

# result = spiralOrder(matrix)

# print("Spiral order:", result)


# +++++++++++++++++++++++++++++++++++++++++++++++
# Q-32 -: Spiral Matrix II
# Without using built-in keyword
# def generateMatrix(n):
#     matrix = [[0] * n for _ in range(n)]

#     top = 0
#     bottom = n - 1
#     left = 0
#     right = n - 1

#     num = 1

#     while top <= bottom and left <= right:

#         for i in range(left, right + 1):
#             matrix[left][i] = num
#             num += 1
#         top += 1

#         for i in range(top, bottom + 1):
#             matrix[i][right] = num
#             num += 1
#         right -= 1

#         if top <= bottom:
#             for i in range(right, left - 1, -1):
#                 matrix[bottom][i] = num
#                 num += 1
#             bottom -= 1

#         if left <= right:
#             for i in range(bottom, top - 1, -1):
#                 matrix[i][left] = num
#                 num += 1
#             left += 1

#     return matrix

# n = int(input("Enter the value of n: "))

# result = generateMatrix(n)

# print("Spiral Matrix: ")

# for row in result:
#     print(*row)



# Another way
# def generateMatrix(n):
#     nums = list(range(1, n * n + 1))
#     matrix = [[0] * n for _ in range(n)]

#     top = 0
#     bottom = n - 1
#     left = 0
#     right = n - 1

#     while nums:

#         for j in range(left, right + 1):
#             matrix[top][j] = nums.pop(0)
#         top += 1

#         for i in range(top, bottom + 1):
#             matrix[i][right] = nums.pop(0)
#         right -= 1

#         if top <= bottom:
#             for j in range(right, left - 1, -1):
#                 matrix[bottom][j] = nums.pop(0)
#             bottom -= 1

#         if left <= right:
#             for i in range(bottom, top - 1, -1):
#                 matrix[i][left] = nums.pop(0)
#             left += 1

#     return matrix


# n = int(input("Enter the value of n: "))

# result = generateMatrix(n)

# print("Spiral Matrix: ")

# for row in result:
#     print(*row)


# +++++++++++++++++++++++++++++++++++++++++++++++++
# Q-33 -: Regular Expression Matching
# Without using built-in keyword
# def isMatch(s, p):
#     m = len(s) 
#     n = len(p)

#     dp = [[False] * (n + 1) for _ in range(m + 1)]

#     dp[0][0] = True

#     for j in range(2, n + 1):
#         if p[j - 1] == '*':
#             dp[0][j] = dp[0][j - 2]

#     for i in range(1, m + 1):
#         for j in range(1, n + 1):

#             if p[j - 1] == "." or p[j - 1] == s[i - 1]:
#                 dp[i][j] = dp[i - 1][j - 1]

#             elif p[j - 1] == "*":
#                 dp[i][j] = dp[i][j - 2]

#                 if p[j - 2] == "." or p[j - 2] == s[i - 1]:
#                     dp[i][j] = dp[i][j] or dp[i - 1][j]

#     return dp[m][n]

# s = input("Enter the strings: ")
# p = input("Enter the pattern: ")

# result = isMatch(s, p)

# print(result)


# Using built-in keyword
# import re

# def isMatch(s, p):
#     return re.fullmatch(p, s) is not None

# s = input("Enter the string: ")
# p = input("Enter the pattern: ")

# result = isMatch(s, p)

# print(result)


# +++++++++++++++++++++++++++++++++++++++++++
# Q-34 -: Sqrt(x)
# Without using built-in keyword
# def mySqrt(x):

#     if x < 2:
#         return x

#     left = 1
#     right = x // 2
#     answer = 0

#     while left <= right:

#         mid = left + (right - left) // 2

#         if mid <= x // mid:
#             answer = mid
#             left = mid + 1

#         else:
#             right = mid - 1

#     return answer

# x = int(input("Enter the number: "))

# result = mySqrt(x)

# print(result)


# Using built-in keyword
# import math

# def mySqrt(x):
#     return math.isqrt(x)

# x = int(input("Enter the number: "))

# result = mySqrt(x)

# print(result)



# +++++++++++++++++++++++++++++++++++++++++
# Q-35 -: Minimum Path Sum
# Without using built-in keyword
# def minPathSum(grid):

#     m = len(grid)
#     n = len(grid[0])

#     dp = [[0] * n for _ in range(m)]

#     dp[0][0] = grid[0][0]

#     for j in range(1, n):
#         dp[0][j] = dp[0][j - 1] + grid[0][j]

#     for i in range(1, m):
#         dp[i][0] = dp[i - 1][0] + grid[i][0]

#     for i in range(1, m):
#         for j in range(1, n):
#             dp[i][j] = grid[i][j] + min(dp[i - 1][j], dp[i][j - 1])

#     return dp[m - 1][n - 1]

# m, n = map(int, input("Enter rows and columns: ").split())

# grid = []

# print("Enter the grid elements row by row: ")

# for i in range(m):
#     row = list(map(int, input().split()))
#     grid.append(row)

# result = minPathSum(grid)

# print("Minimum Path Sum: ", result)


# ++++++++++++++++++++++++++++++++++++++++++++++++++++++
# Q-36 -: Climbing Stairs
# def climbingStairs(n):
#     if n <= 2:
#         return n

#     dp = [0] * (n + 1)

#     dp[1] = 1
#     dp[2] = 2

#     for i in range(3, n + 1):
#         dp[i] = dp[i - 1] + dp[i - 2]

#     return dp[n]

# n = int(input("Enter the number: "))

# result = climbingStairs(n)

# print(result)


# Another way
# def climbingStairs(n):
#     if n <= 2:
#         return n

#     prev2 = 1
#     prev1 = 2

#     for i in range(3, n + 1):
#         current = prev1 + prev2

#         prev2 = prev1
#         prev1 = current
#     return prev1

# n = int(input("Enter the number: "))

# result = climbingStairs(n)

# print(result)


# +++++++++++++++++++++++++++++++++++++++++++++++++++++
# Q-37 -: Edit Distance
# Manual approach
# def minDistance(w1, w2):

#     m = len(w1)
#     n = len(w2)

#     dp = [[0] * (n + 1) for _ in range(m + 1)]

#     for i in range(m + 1):
#         dp[i][0] = i

#     for j in range(n + 1):
#         dp[0][j] = j

#     for i in range(m + 1):
#         for j in range(n + 1):

#             if w1[i - 1] == w2[j - 1]:
#                 dp[i][j] = dp[i - 1][j - 1]

#             else:
#                 insert = dp[i][j - 1]
#                 delete = dp[i -1][j]
#                 replace = dp[i - 1][j - 1]

#                 dp[i][j] = 1 + min(insert, delete, replace)

#     return dp[m][n]

# word1 = input("Enter the first word: ")
# word2 = input("Enter the second word: ")

# result = minDistance(word1, word2)

# print(result)


# +++++++++++++++++++++++++++++++++++++++++++++++++
# Q-38 -: Sort Colors
# Normal way
# def sortColors(nums):
#     count0 = 0
#     count1 = 0
#     count2 = 0

#     for num in nums:
#         if num == 0:
#             count0 += 1
#         elif num == 1:
#             count1 += 1
#         else:
#             count2 += 1

#     index = 0

#     for _ in range(count0):
#         nums[index] = 0
#         index += 1

#     for _ in range(count1):
#         nums[index] = 1
#         index += 1

#     for _ in range(count2):
#         nums[index] = 2
#         index += 1

# nums = list(map(int, input("Enter array elements: ").split()))

# sortColors(nums)

# print("Sorted array: ", *nums)


# Using Dutch National Flag Algorithm
# def sortColors(nums):
#     low = 0
#     mid = 0
#     high = len(nums) - 1

#     while mid <= high:

#         if nums[mid] == 0:
#             nums[low], nums[mid] = nums[mid], nums[low]
#             low += 1
#             mid += 1

#         elif nums[mid] == 1:
#             mid += 1

#         else:
#             nums[mid], nums[high] = nums[high], nums[mid]
#             high -= 1

# nums = list(map(int, input("Enter array elements: ").split()))

# sortColors(nums)

# print("Sorted array: ", *nums)


# +++++++++++++++++++++++++++++++++++++++++++++++++++++
# Q-39 -: Combinations
# Without using built-in keyword
# def combine(n, k):

#     result = []
#     current = []

#     def backtrack(start):
#         if len(current) == k:
#             result.append(current.copy())
#             return

#         for i in range(start, n + 1):
#             current.append(i)

#             backtrack(i + 1)

#             current.pop()

#     backtrack(1)

#     return result

# n = int(input("Enter n: "))
# k = int(input("Enter k: "))

# result = combine(n, k)

# print("All possible combinations: ")

# for combination in result:
#     print(combination)



# Using built-in keyword
from itertools import combinations

def combine(n, k):
    return [list(c) for c in combinations(range(1, n + 1), k)]

n = int(input("Enter n: "))
k = int(input("Enter k: "))

result = combine(n, k)

print("All possible combinations: ")

for combination in result:
    print(combination)









# ++++++++++++++++++++++++++++++++++++++++++++++++++++++++
# Q-1 -: Two SUM (without built-in use)

# n = int(input())

# arr = []  # arr = [1,4,4,5,7]
# for i in range(n):
#     arr.append(int(input()))

# target = int(input())

# found = False

# for i in range(n):
#     for j in range(i+1, n):
#         if arr[i] + arr[j] == target:
#             print(i, j)
#             found = True
#             break

#     if found:
#         break



# Two SUM (using built-in keyword)
# n = int(input())

# arr = []
# for i in range(n):
#     arr.append(int(input()))

# target = int(input())

# seen = {}

# for i in range(n):
#     required = target - arr[i]

#     if required in seen:
#         print(seen[required], i)
#         break

#     seen[arr[i]] = i

# +++++++++++++++++++++++++++++++++++++++++++++

# Q-2 -: Palindrome Number -: Given an integer x, return true if x is a palindrome, and false otherwise. (without built-in use)
# x = int(input())

# if x < 0:
#     print("False")
# else:
#     original = x
#     reversed = 0

#     while x > 0:
#         digit = x % 10
#         reversed = reversed * 10 + digit
#         x = x // 10

#     if original == reversed:
#         print("True")
#     else:
#         print("False")


# Using Built-in keyword
# x = int(input())

# if x < 0:
#     print("False")
# else:
#     s = str(x)
#     if s == s[::-1]:
#         print("True")
#     else:
#         print("False")


# Leetcode Optimize one
# x = int(input())

# if x < 0:
#     print("False")

# if x % 10 == 0 and x != 0:
#     print("False")

# reversed_half = 0

# while x > reversed_half:
#     reversed_half = reversed_half * 10 + x % 10
#     x //= 10
# if x == reversed_half or x == reversed_half // 10:
#     print("True")

# ++++++++++++++++++++++++++++++++++++++++++++++

# Q-3 -: Remove Duplicates from Sorted Array (Without using Built-in keyword)
# n = int(input())

# arr = []
# for i in range(n):
#     arr.append(int(input()))

# if n == 0:
#     print(0)
# else :
#     k = 1
#     for i in range(1, n):
#         if arr[i] != arr[k-1]:
#             arr[k] = arr[i]
#             k += 1
#     print(k)

#     for i in range(k):
#         print(arr[i], end=" ")

# Using Built-in keyword
# n = int(input())

# arr = []
# for i in range(n):
#     arr.append(int(input()))

# unique = []
# for i in range(n):
#     if i == 0 or arr[i] != arr[i-1]:
#         unique.append(arr[i])

# print(len(unique))

# for i in range(len(unique)):
#     print(unique[i], end=" ")


# Leetcode optimized one
# n = int(input())

# arr = []
# for i in range(n):
#     arr.append(int(input()))

# k = 1

# for i in range(1, len(arr)):
#     if arr[i] != arr[k-1]:
#         arr[k] = arr[i]
#         k += 1

# print(k)
# for i in range(k):
#     print(arr[i], end=" ")

# +++++++++++++++++++++++++++++++++++++++


# Q-4 -: Remove Element

# Without using built-in keyword
# n = int(input())

# arr = []
# for i in range(n):
#     arr.append(int(input()))

# val = int(input())
# k = 0

# for i in range(n):
#     if arr[i] != val:
#         arr[k] = arr[i]
#         k += 1

# print(k)

# for i in range(k):
#     print(arr[i], end=" ")




# Using built-in keyword
# n = int(input())

# arr = []
# for i in range(n):
#     arr.append(int(input()))

# val = int(input())
# k = 0

# while k < len(arr):
#     if arr[k] == val:
#         arr.pop(k)
#     else:
#         k += 1

# print(k)

# for i in range(k):
#     print(arr[i], end=" ")



#  Leetcode optimized way
# n = int(input())

# arr = []
# for i in range(n):
#     arr.append(int(input()))

# val = int(input())

# left = 0
# right = n - 1

# while left <= right:
#     if arr[left] == val:
#         arr[left] = arr[right]
#         right -= 1
#     else:
#         left += 1

# print(left)

# for i in range(left):
#     print(arr[left], end=" ")


# ++++++++++++++++++++

# Q-5 -: Reverse Integer
# Without using built-in keyword.

# x = int(input())

# sign = 1
# if x < 0:
#     sign = -1
#     x = -x


# reverse = 0

# while x != 0:
#     digit = x % 10
#     x = x // 10

#     if reverse > 214748364:
#         print(0)
#         break
#     if reverse == 214748364 and digit > 7:
#         print(0)
#         break

#     reverse = reverse * 10 + digit
# else:
#     reverse = reverse * sign
#     if reverse < -214748364 and reverse > 214748364:
#         print(0)
#     else:
#         print(reverse)


# Using built-in keyword

# x = int(input())

# if x < 0:
#     result = -int(str(-x)[::-1])
# else:
#     result = int(str(x)[::-1])

# if result < -2147483648 or result > 2147483647:
#     print(0)
# else:
#     print(result)


# Optimized version
# x = int(input())

# sign = -1 if x < 0 else 1
# x = abs(x)

# reverse = 0

# while x > 0:
#     digit = x % 10
#     x = x // 10

#     if reverse > (2**31 - 1 - digit) // 10:
#         print(0)

#     reverse = reverse * 10 + digit

# print(sign * reverse)

# +++++++++++++++++++++++++++++++++

# Q-6 -: Find the Index of the First Occurrence in a String
# Without using built-in keyword

# hystack = input()
# needle = input()

# n = len(hystack)
# m = len(needle)

# index = -1

# for i in range(n - m + 1):
#     found = True

#     for j in range(m):
#         if hystack[i + j] != needle[j]:
#             found = False
#             break

#     if found:
#         index = i
#         break

# print(index)


# Using built-in keyword
# hystack = input()
# needle = input()

# index = hystack.find(needle)
# print(index)


# ++++++++++++++++++++++++++++++++++++

# Q - 7 -: Find First and Last Position of Element in Sorted Array
# Without using built-in keyword

# n = int(input())

# arr = []
# for i in range(n):
#     arr.append(int(input()))

# target = int(input())

# # For first occurrence
# left = 0
# right = n - 1
# first = -1

# while left <= right:

#     mid = (left + right) // 2

#     if arr[mid] == target:
#         first = mid
#         right = mid - 1
#     elif arr[mid] < target:
#         left = mid + 1
#     else:
#         left = mid - 1

# # For last occurrence
# left = 0
# right = n - 1
# last = -1

# while left <= right:

#     mid = (left + right) // 2

#     if arr[mid] == target:
#         last = mid
#         left = mid + 1
#     elif arr[mid] < target:
#         left = mid + 1
#     else:
#         right = mid - 1

# print(first, last)

# Using built-in keyword
# from bisect import bisect_left, bisect_right

# n = int(input())

# arr = []
# for i in range(n):
#     arr.append(int(input()))

# target = int(input())

# left = bisect_left(arr, target)
# right = bisect_right(arr, target) - 1

# if left == n or arr[left] != target:
#     print(-1, -1)
# else:
#     print(left, right)

# ++++++++++++++++++++++++++++++++++++++++++

# Q-8 -: Longest Substring Without Repeating Characters
# Without using built-in keyword

# s = input()

# max_length = 0

# for i in range(len(s)):

#     current_len = 0

#     for j in range(i, len(s)):

#         duplicate = False

#         for k in range(i, j):
#             if s[k] == s[j]:
#                 duplicate = True
#                 break

#         if duplicate:
#             break

#         current_len += 1

#     if current_len > max_length:
#         max_length = current_len

# print(max_length)


# Using built-in keyword
# s = input()

# seen = set()

# left = 0
# max_length = 0

# for right in range(len(s)):

#     while s[right] in seen:
#         seen.remove(s[left])
#         left += 1

#     seen.add(s[right])

#     curr_len = right - left + 1

#     if curr_len > max_length:
#         max_length = curr_len

# print(max_length)


# Optimized for leetcode
# s = input()

# last = [-1] * 128
# left = 0
# max_length = 0

# for right, char in enumerate(s):
#     index = ord(char)

#     if last[index] >= left:
#         left = last[index] + 1

#     last[index] = right

#     length = right - left + 1

#     if length > max_length:
#         max_length = length

# print(max_length)

# +++++++++++++++++++++++++++++++++++++
# Q-9 -: Power of Two
# Without using built-in keyword

# n = int(input())

# if n <= 0:
#     print("False")
# else:
#     while n % 2 == 0:
#         n = n // 2

#     if n == 1:
#         print("True")
#     else:
#         print("False")


# Using built-in keyword
# n = int(input())

# if n > 0 and bin(n).count("1") == 1:
#     print("True")
# else:
#     print("False")

# +++++++++++++++++++++++++++++++++++++++++++

# Q - 10 -: Roman to Integer
# Without using built-in keyword

# s = input().strip()

# total = 0

# for i in range(len(s)):
#     if s[i] == "I":
#         current = 1
#     elif s[i] == "V":
#         current = 5
#     elif s[i] == "X":
#         current = 10
#     elif s[i] == 'L':
#         current = 50
#     elif s[i] == 'C':
#         current = 100
#     elif s[i] == 'D':
#         current = 500
#     else:
#         current = 1000

#     if i + 1 < len(s):
#         if s[i + 1] == "I":
#             next_value = 1
#         elif s[i + 1] == 'V':
#             next_value = 5
#         elif s[i + 1] == 'X':
#             next_value = 10
#         elif s[i + 1] == 'L':
#             next_value = 50
#         elif s[i + 1] == 'C':
#             next_value = 100
#         elif s[i + 1] == 'D':
#             next_value = 500
#         else:
#             next_value = 1000

#     else:
#         next_value = 0

#     if current < next_value:
#         total = total - current
#     else:
#         total = total + current

# print(total)

# Using built-in keyword
s = input().strip()

values = {
    "I" : 1,
    'V': 5,
    'X': 10,
    'L': 50,
    'C': 100,
    'D': 500,
    'M': 1000
}

total = 0

for i in range(len(s)):
    if i + 1 < len(s) and values[s[i]] < values[s[i + 1]]:
        total = total - values[s[i]]
    else:
        total = total + values[s[i]]

print(total)