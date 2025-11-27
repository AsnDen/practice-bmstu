import sys

lst = sys.argv[1:]

if not lst:
    print('There is no elements')
    quit()

print(f'Max element is {max(lst)}')

