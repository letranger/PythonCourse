#!/usr/bin/env python3

def p(x):
    return 2*x

a = 3
b = "TEST"
print(a)
print(b)
print(p(a))
print(type(a))
'''
xAlso remark
'''
while x := input():
    try:
        print(f'value: {int(x)}')
    except ValueError:
        print(f'Not integer')
        break;
