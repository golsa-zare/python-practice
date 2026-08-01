ones = {
    0: "",
    1: "یک",
    2: "دو",
    3: "سه",
    4: "چهار",
    5: "پنج",
    6: "شش",
    7: "هفت",
    8: "هشت",
    9: "نه"
}

teens = {
    10: "ده",
    11: "یازده",
    12: "دوازده",
    13: "سیزده",
    14: "چهارده",
    15: "پانزده",
    16: "شانزده",
    17: "هفده",
    18: "هجده",
    19: "نوزده"
}

tens = {
    2: "بیست",
    3: "سی",
    4: "چهل",
    5: "پنجاه",
    6: "شصت",
    7: "هفتاد",
    8: "هشتاد",
    9: "نود"
}

hundreds = {
    1: "صد",
    2: "دویست",
    3: "سیصد",
    4: "چهارصد",
    5: "پانصد",
    6: "ششصد",
    7: "هفتصد",
    8: "هشتصد",
    9: "نهصد"
}


units = {
    0: "",
    1: "هزار",
    2: "میلیون",
    3: "میلیارد",
    4: "بیلیون",
    5: "تریلیون",
    6: "کوادریلیون",
    7: "کوینتیلیون",
    8: "سکستیلیون",
    9: "سپتیلیون",
    10: "اکتیلیون",
    11: "نانیلیون",
    12: "دسیلیون",
    13: "گوگول"
}

def convert_three_digits(number):
    """
    Convert a number from 0 to 999 into Persian words
    """
    parts = []

    hundreds_digit = number // 100
    if hundreds_digit != 0:
        parts.append(hundreds[hundreds_digit])

    last_two_digits = number % 100

    if 10 <= last_two_digits <= 19:
        parts.append(teens[last_two_digits])
    else:
        tens_digit = last_two_digits // 10
        ones_digit = last_two_digits % 10

        if tens_digit != 0:
            parts.append(tens[tens_digit])

        if ones_digit != 0:
            parts.append(ones[ones_digit])

    return " و ".join(parts)


def split_into_groups(number_string):
    """
    Split number string into groups of 3 digits 

    """
    groups = []

    while len(number_string) > 0:
        groups.append(number_string[-3:])
        number_string = number_string[:-3]

    groups.reverse()
    return groups



def number_to_farsi(number_string):
    """
    Convert full number string into Persian words.
    """

    if number_string == "0":
        return "صفر"

    groups = split_into_groups(number_string)
    result_parts = []
    total_groups = len(groups)

    for index in range(total_groups):
        group_value = int(groups[index])

        if group_value == 0:
            continue

        group_text = convert_three_digits(group_value)

        power = total_groups - index - 1

        if power in units:
            unit_name = units[power]
        else:
            unit_name = "10^" + str(power * 3)

        if unit_name != "":
            group_text += " " + unit_name

        result_parts.append(group_text)

    return " و ".join(result_parts)


user_number = input("Enter number: ")
print(number_to_farsi(user_number))
input()