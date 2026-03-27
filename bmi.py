name = input('What is your name: ')
height = float (input('what is your height(meter); '))
weight = float (input('what is your weight(kilogram); '))
bmi = weight/height**2


print('----------my info----------')
print(f'Name: {name}')
print(f'Height: {height} m.')
print(f'Weight: {weight} kg.')
print(f'BMI: {bmi:.2f}.')
print('---------------------------')