# slicing
# def is_palindrome(s):
#     s = s.lower().replace(" ", "")
#     return s == s[::-1]

# text = input()

# if is_palindrome(text):
#     print("Yes")
# else:
#     print("No")

# 2 pointers

def is_palindrome(s):
    s = s.lower().replace(" ", "")
    left, right = 0, len(s) - 1
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True

text = input("Enter text: ")   # take input

if is_palindrome(text):        # call the function
    print("Yes")
else:
    print("No")