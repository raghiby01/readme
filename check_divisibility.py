def check_divisibility(num):
    if num % 5 == 0:
        return f'{num} is divisible by 5.'
    else:
        return f'{num} is not divisible by 5.'

# Example usage
if __name__ == '__main__':
    number = int(input('Enter a number: '))
    print(check_divisibility(number))