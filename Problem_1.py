"""
Problem 1 : Multiples of 3 or 5

If we list all the natural numbers below 10 that are multiples of 3 or 5, we get 3, 5, 6 and 9. The sum of these multiples is 23.
Find the sum of all the multiples of 3 or 5 below 1000.

"""

def multiples_of_3_or_5(limit_number):
    sum_multiples = 0
    for number in range(limit_number):
        if number % 3 == 0 or number % 5 == 0:
            sum_multiples += number
    return sum_multiples

if __name__ == "__main__":
    print(multiples_of_3_or_5(1000))