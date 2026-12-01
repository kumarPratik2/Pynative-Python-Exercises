#Given a “list of lists,” access a specific item hidden inside the inner list.

list1 = [[1, 2], [3, 4, 5], [6, 7]]
goal = int(input('Enter a number you want to find in the list: '))

found = False
for i in range(len(list1)):
                for j in range(len(list1[i])):
                    if list1[i][j] == goal:
                        found = True
                        print(f'Accessed value {goal} at element {j+1} of sublist {i+1}')
if not found:
     print(f'{goal} does not exist in the given list')