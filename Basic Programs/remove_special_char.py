original_string="Hello$ $Wor$ld"

#remove special char with char before special char
#Hell  Wold
# result = ''
# for char in original_string:
#     print(char + 1)
#     if char !='$':
#         result = result + char
# print(result)
# print('\n')
# print("#######################")
#
text = "Hello World from Python"
words = text.split()  # By default, splits on whitespace
print(type(words))
print(words)

sentence = ' '.join(words)
print(sentence)

print(sentence.find('Python'))

