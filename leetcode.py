# def is_palindrome(s):
#     s2 = ""
#     for char in s:
#         if char.isalnum():
#             s2 += char.lower()

#     return s2 == s2[::-1]

# s = "A man, a plan, a canal: Panama"
# print(is_palindrome(s))
print("-------------------------------------------------------------")
# Given a sorted array of distinct integers and a target value, 
# return the index if the target is found. If not, return the index where it would be if it were inserted in order.

def searchInsert(self, nums: list[int], target: int) -> int:
    for i in range(0,len(nums)-1):
        return nums[i] == target:
            return i
        else:
            return len(nums)