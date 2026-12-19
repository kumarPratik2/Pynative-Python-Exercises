#Write a check to see if a certain value exists within a list and print a message based on the result.

inventory = ['Laptop', 'Mouse', 'Monitor', 'Keyboard']
target = input('Enter the name of the item you want to find in inventory: ').title().strip()
print(f'Is {target} in inventory?: {target in inventory}')