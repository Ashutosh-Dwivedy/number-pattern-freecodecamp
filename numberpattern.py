def number_pattern(n):
    num = ''
    for i in range(1, (n+1)):
        num += str(i) + ' '
    if type(n) != int:
        print('Argument must be an integer value')
    if n<1:
        print('Argument must be an integer greater than 0')
    return num
n = int(input('Enter a number: '))
print(number_pattern(n))