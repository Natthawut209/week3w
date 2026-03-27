# g1 = float(input('enter gpa term1: '))#input
# g2 = float(input('enter gpa term2: '))#input
# g3 = float(input('enter gpa term3: '))#input
# g4 = float(input('enter gpa term4: '))#input

# s1, s2, s3, s4 = input('enter 4 gpa seperate with space bar: ').split(' ')
# g1 = float(s1)
# g2 = float(s2)
# g3 = float(s3)
# g4 = float(s4)

g1, g2, g3, g4 = map (float, input('enter 4 gpa seperate with space bar: ').split(','))

gpa = (g1 + g2 + g3 + g4) / 4 #process

print(f'gpa = {gpa:.2f}') #output
print('gpa = ', gpa, 'total')