#mulitiplication of tuples
tuple1 = (4,3,2,2,-1,18)
tuple2 = (2,4,8,8,3,2,9)
def calculate(numbers):
    answer = 1
    for i in numbers:
        answer = i*answer
    return answer

print(calculate(tuple1))
print(calculate(tuple2))
