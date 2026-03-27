km = float(input('enter speed (kmph): '))  #input
mph = km/1.60934  #process
print(f'speed: {km:.4f} kmph = {mph:.4f} mph')  #output
print('speed: {:.4f} kmph = {:.4f} mph'.format(km,mph))  #output
print('speed: %.4f kmph = %.4f mph'%(km, mph))  #output
print(f'speed: {round(km, 4)} kmph = {round(mph, 4)} mph')  #output