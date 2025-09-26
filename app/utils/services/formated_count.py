def format_number_with_spaces(number):
    num_str = str(number)
    if '.' in num_str:
        integer_part, fractional_part = num_str.split('.')
    else:
        integer_part, fractional_part = num_str, None

    formatted_integer = ''
    for i, digit in enumerate(reversed(integer_part)):
        if i > 0 and i % 3 == 0:
            formatted_integer = ' ' + formatted_integer
        formatted_integer = digit + formatted_integer

    return formatted_integer if fractional_part is None else f"{formatted_integer}.{fractional_part}"