# Function 1 : Lists - Removing Duplicates and Sorting
# This function takes a list of numbers and returns a sorted list with duplicates removed.
# New thing used: set() removes duplicates automatically since sets cannot contain repeated elements.
def remove_duplicates_and_sort(numbers):
  # Convert list to a set to remove duplicates
  result = list(set(numbers))
  # Sort the list in ascending order
  result.sort()
  # Return the cleaned-up list
  return (result)

numbers = [1, 2, 1, 1, 3, -2, 4, 3, 3, 5]
# Print the result to see the sorted list without duplicates
print(remove_duplicates_and_sort(numbers))
# Expected output: [-2, 1, 2, 3, 4, 5]


# Function 2 : Single-Dimensional Arrays - Cumulative Sum
# This function takes an array (list) of numbers and returns a new list 
# where each element is the sum of all previous elements up to that point.
# New thing used: accumulator variable 'total' that keeps a running sum.
def cumulative_sum(arr):
    result = []      # Create an empty list to store cumulative sums
    total = 0        # Initialize the running total
    # Loop through each value in the list
    for value in arr:
        total += value            # Add current value to total
        result.append(total)      # Append the updated total to result list
    return result                 # Return the final list of cumulative sums

# Print cumulative sum for [1,2,3]
print(cumulative_sum([1, 2, 3]))
# Expected output: [1, 3, 6]


# Function 3 : Slicing - Extracting Every Nth Element
# This function takes a list and a step value N and returns every Nth element.
# New thing used: range(start, stop, step) to skip through list indices by the chosen step size.
def slice_every_nth(lst, step):
    result = []   # Create a list to store the selected elements
    # Use a for loop to go through the list in jumps of 'step'
    for i in range(0, len(lst), step):
        result.append(lst[i])    # Add every Nth element to the result list
    return result                # Return the final sliced list

my_list = [10, 20, 30, 40, 50, 60]
# Print every 2nd element from the list
print(slice_every_nth(my_list, 2))
# Expected output: [10, 30, 50]


# Function 4 : Arithmetic Operations with Arrays - Dot Product
# This function takes two lists of the same length and returns their dot product.
# The dot product = (a1*b1 + a2*b2 + ... + an*bn)
# New thing used: zip() pairs up elements from both lists for easy multiplication.
def dot_product(list1, list2):
    # Multiply each pair of corresponding elements and sum them up
    return sum(a * b for a, b in zip(list1, list2))

list1 = [10, 20, 30]
list2 = [1, 2, 3]
# Print the dot product
print(dot_product(list1, list2))
# Expected output: 140


# Function 5 : Arithmetic Operations with Arrays - Matrix Multiplication
# This function takes two 2D lists (matrices) and returns their matrix product.
# The result matrix's element at position [i][j] is found by multiplying
# row i of the first matrix by column j of the second matrix and summing the products.
# New thing used: triple nested loops → one for row, one for column, one for multiplication and summation.
def matrix_multiplication(matrix1, matrix2):
    # Create a result matrix filled with zeros (same size as final product)
    result = [[0 for _ in range(len(matrix2[0]))] for _ in range(len(matrix1))]
    
    # Outer loop: goes through each row of the first matrix
    for i in range(len(matrix1)):
        # Middle loop: goes through each column of the second matrix
        for j in range(len(matrix2[0])):
            # Inner loop: multiplies matching elements and adds them up
            for k in range(len(matrix2)):
                # Multiply element from row i and column k of matrix1 
                # by element from row k and column j of matrix2
                # Then add it to the running total for result[i][j]
                result[i][j] += matrix1[i][k] * matrix2[k][j]
    # Return the final multiplied matrix
    return result

# Example matrices to multiply
matW = [
    [13, 4, 5],
    [2, -9, 7],
    [7, 3, 19]
]

matZ = [
    [2, 1, 5],
    [3, 7, 9],
    [-1, 13, 19]
]

# Call the function and store the result
product = matrix_multiplication(matW, matZ)
# Print the final matrix product
print(product)
# Expected output: [[29, 130, 197], [-53, 105, 136], [16, 285, 425]]