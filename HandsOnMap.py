number1 = [1,2,3]
number2 = [4,5,6]
result = map(lambda x,y: x+y, number1, number2)
print("Addition of two lists:", list(result))

num = [1,2,3,4,5]
def square(n):
    return n*n
square = list(map(square, num))
print("Square of numbers in the list:", square)