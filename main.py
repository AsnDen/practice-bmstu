import sys

ln = int(sys.argv[1])
lst = list(map(int, sys.argv[2:2+ln]))

if not lst or len(lst) < ln:
    print('List is not full')
    quit()

print(f'Max element is {max(lst)}')

