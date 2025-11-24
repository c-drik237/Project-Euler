"""
A palindromic number reads the same both ways. The largest palindrome made from the product of two 2-digit numbers is
9009 = 91 x 99.

Find the largest palindrome made from the product of two 
3-digit numbers.

"""

def is_palindrome(number):
    str_number = str(number)
    inverse_strnumber = str_number[::-1]
    if str_number == inverse_strnumber:
        return True
    return False

def palindrome():
    largest_palindrome = None
    a = 0
    b = 0
    for i in range(1000):
        for j in range(1000):
            palindrome = i * j
            if is_palindrome(palindrome):
                if largest_palindrome == None or palindrome > largest_palindrome:
                    largest_palindrome = palindrome
                    a = i
                    b = j
    print(f"Le plus grand palindrome est {largest_palindrome} et resute du produit entre {a} et {b}")
        
            
            

if __name__ == "__main__":

    palindrome()