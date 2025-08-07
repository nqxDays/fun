def sum_range(a, b):
    if a > b:
        a, b = b, a
    return sum(range(a, b + 1))


print("-" * 100)

def product_of_list(lst):
    result = 1
    for num in lst:
        result *= num
    return result

print("-" * 100)

def find_min(lst):
    if not lst:
        return None  
    return min(lst)

print("-" * 100)

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            return False
    return True

def count_primes(lst):
    return sum(1 for num in lst if is_prime(num))

print("-" * 100)

def remove_number(lst, number):
    count = 0
    i = 0
    while i < len(lst):
        if lst[i] == number:
            lst.pop(i)
            count += 1
        else:
            i += 1
    return count

print("-" * 100)

def merge_lists(lst1, lst2):
    return lst1 + lst2

print("-" * 100)
def power_list(lst, power):
    return [x ** power for x in lst]


