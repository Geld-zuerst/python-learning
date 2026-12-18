# def is_palindrome(s):
#     s2 = ""
#     for char in s:
#         if char.isalnum():
#             s2 += char.lower()

#     return s2 == s2[::-1]

# s = "A man, a plan, a canal: Panama"
# print(is_palindrome(s))

def generate_pascals_triangle(numRows):
    triangle = []

    for i in range(numRows):
        row = [1] * (i + 1)
        for j in range(1, i):
            row[j] = triangle[i - 1][j - 1] + triangle[i - 1][j]
        triangle.append(row)

    return triangle


numRows = 5
print(generate_pascals_triangle(numRows))