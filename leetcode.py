# def is_palindrome(s):
#     s2 = ""
#     for char in s:
#         if char.isalnum():
#             s2 += char.lower()

#     return s2 == s2[::-1]

# s = "A man, a plan, a canal: Panama"
# print(is_palindrome(s))

# def generate_pascals_triangle(numRows):
#     triangle = []

#     for i in range(numRows):
#         row = [1] * (i + 1)
#         for j in range(1, i):
#             row[j] = triangle[i - 1][j - 1] + triangle[i - 1][j]
#         triangle.append(row)

#     return triangle


# numRows = 5
# print(generate_pascals_triangle(numRows))


# nums = [2,2,5]
# list = []
# for i in range(len(nums)):
#     for j in range(i+1,len(nums)+1):
#         list.append[nums[i,j]]

# print(list)

arr = [2,2,5]
arr2 = []
for i in range(len(arr)):
    for j in range(i + 1, len(arr) + 1):
        arr2.append(arr[i:j])


mins = [min(subarray) for subarray in arr2]
maxes = [max(subarray) for subarray in arr2]

list1 = mins
list2 = maxes


add = 0
for i in range(len(list1)):
    add+=int(list1[i]/list2[i])
print(add)