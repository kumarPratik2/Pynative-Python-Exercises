#In a list of strings, identify which string has the most characters.
Words = ['PHP', 'Exercises', 'Backend', 'Python']

longest = max(Words, key = len)
print(f'Longest word:{longest}')