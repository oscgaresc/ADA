"""
Given two integer arrays a, b, both of length >= 1,
create a program that returns true if the sum of the
squares of each element in a is strictly greater than
the sum of the cubes of each element in b.

array_madness([4, 5, 6], [1, 2, 3]) => True #because 4 ** 2 + 5 ** 2 + 6 ** 2 > 1 ** 3 + 2 ** 3 + 3 ** 3
"""
def array_madness(a,b):
    # Ready, get, set, GO!!!
    squares = 0
    cubes = 0
    
    for i in a:
        squares += i**2
    for j in b:
        cubes += j**3
    
    return squares > cubes

print(array_madness([4, 5, 6], [1, 2, 3]))
print(array_madness([1, 2, 3],[4, 5, 6]))
print(array_madness([3,4,5],[2,3,4]))

# Alternativa
def array_madness2(a,b):
    return sum(x**2 for x in a) > sum(x**3 for x in b)

print(array_madness2([4, 5, 6], [1, 2, 3]))
print(array_madness2([1, 2, 3],[4, 5, 6]))
print(array_madness2([3,4,5],[2,3,4]))