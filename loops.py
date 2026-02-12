def count_evens(numbers):
    """
    so here I am creating a function that will identify even numbers and return them in a seperate list
    """
    even_numbers = []
    for i in range(len(numbers)):
        if i % 2 == 0:
            even_numbers.append(i)
    return even_numbers
print(count_evens([1,2,4,5,6,7,8,9,11,0]))

def sum_until_limit(numbers, limit):
    """
    so here I am creating a function that will print numbers in a list and stop at a certion put limit even if the numbers isn't in the list
    so it must return a new list of the requested numbers
    """
    new_list = []
    for i in range(len(numbers)):
        if i < limit:
            new_list.append(numbers[i])
    return new_list
print(sum_until_limit([10, 20,30,45,67, 88, 50,120], 100))
 
def create_multiplication_table(number, multiples_of):
    """
    so here I will be creating a multiplication table 
    """
    multiple_table = []
    # Expect `number` to be an int and `multiples_of` to be how many multiples to generate
    for i in range(1, multiples_of + 1):
        multiple = number * i
        multiple_table.append(f"{number} * {i} = {multiple}")
    return multiple_table


print(create_multiplication_table(5, 12)) 
            