# put the tuple values
# create  function to calculate the product of items in a tuple  based on user input
# the tuple function calculates all of the numbers in a tuple multiplied together


def tupleProduct(tuple):
    product = 1
    for i in tuple:
        product = product * i
    return  'The product of this tuple is :' , product

    

tupl1 = (4 , 3 , 2 , 2 , -1 ,18)
tup2 = (2 , 4 , 8 , 8 , 3 , 2 , 9)

print(tupleProduct(tupl1))
print(tupleProduct(tup2))