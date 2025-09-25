# Even or Odd

def even_or_odd(number):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"

# Convert a  number to a string
def number_to_string(num):
    return str(num)


# Vowel Count
def get_count(string):
    return sum(1 for char in string if char in "aeiou")




