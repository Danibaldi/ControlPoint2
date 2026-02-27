def create_phone_number(lst: list) -> str:
    """Решение для Задачи 1"""
    result = f"({lst[0]}{lst[1]}{lst[2]}) {lst[3]}{lst[4]}{lst[5]}-{lst[6]}{lst[7]}{lst[8]}{lst[9]}"
    return result

def duplicate_encode(text: str) -> str:
    """Решение для Задачи 2"""
    result = ""
    for sb in text:
        similar_character_counter = 0
        for tsb in text:
            if tsb.lower() == sb.lower():
                similar_character_counter += 1
        if similar_character_counter <= 1:
            result += "("
        else:
            result += ")"
    return result

def is_valid_walk(walk: list) -> bool:
    """Решение для Задачи 3"""
    result = False
    if len(walk) == 10:
        x = 0
        y = 0
        for move in walk:
            if move == 'n':
                y += 1
            if move == 's':
                y -= 1
            if move == 'e':
                x += 1
            if move == 'w':
                x -= 1
            if x == 0 and y == 0:
                result = True
    return result

def move_zeros(lst: list) -> list:
    """Решение для Задачи 4"""
    result = []
    zero_count = 0
    for number in lst:
        if number == 0:
            zero_count += 1
        else:
            result.append(number)
    while zero_count > 0:
        result.append(0)
        zero_count -= 1
    return result

def find_uniq(lst: list):
    """Решение для Задачи 5"""
    result = 0
    main_number = 0
    if lst[0] == lst[1]:
        main_number = lst[0]
    else:
        if lst[1] == lst[2]:
            main_number = lst[1]
        else:
            main_number = lst[0]
    for number in lst:
        if number != main_number:
            result = number
    return result