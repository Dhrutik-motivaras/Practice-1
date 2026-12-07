# vowels and consonants
# text = input()

# vowels = 0
# consonants = 0
# for ch in text.lower():
#     if ch.isalpha():
#         if ch in "aeiou":
#             vowels += 1
#         else:
#             consonants += 1
# print(vowels, consonants)

# move 0's to the end

# arr = list(map(int, input().split()))

# result = []

# for x in arr:
#     if x != 0:
#         result.append(x)

# zeros = len(arr) - len(result)
# result = result + [0] * zeros

# print(*result)

# shorter version
arr = list(map(int, input().split()))
result = [x for x in arr if x != 0]
print(*(result + [0] * (len(arr) - len(result))))