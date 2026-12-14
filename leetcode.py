def is_palindrome(s):
    s2 = ""
    for char in s:
        if char.isalnum():
            s2 += char.lower()

    return s2 == s2[::-1]

s = "A man, a plan, a canal: Panama"
print(is_palindrome(s))