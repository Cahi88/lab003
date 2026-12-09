# Радышев А.И Лабораторная работа №3 Вариант 13

# Способ 1:
# Перебрать все правила и выбрать самый длинный префикс.

# Способ 2:
# Создать словарь и постепенно убирать последние буквы кода.

# Выбираю второй способ.
# Он проще, так как первое найденное совпадение будет самым длинным.

def solve(rules, codes):
    departments = {}

    for prefix, department in rules:
        departments[prefix] = department

    result = []

    for code in codes:
        current = code

        while current != "":
            if current in departments:
                result.append(departments[current])
                break
            current = current[:-1]
        else:
            result.append(None)

    return result


# Проверка 01
rules1 = [('А', 'Общий'), ('АБ', 'Склад')]
codes1 = ['АБВ', 'АВ', 'Б']
expected1 = ['Склад', 'Общий', None]

result1 = solve(rules1, codes1)

print("Проверка 01")
print("Ожидалось:", expected1)
print("Получилось:", result1)
print("Совпадает:", expected1 == result1)


# Проверка 02
rules2 = [('A', 'Х' 'ABC' 'z' 'AB' 'y' )]
codes2 = ['ab', 'AB']
expected2 = [None, 'Х']

result2 = solve(rules2, codes2)

print("\nПроверка 02")
print("Ожидалось:", expected2)
print("Получилось:", result2)
print("Совпадает:", expected2 == result2)

# Проверка 03
rules3 = [
    ('К', 'Первый отдел'),
    ('КОМ', 'Третий отдел'),
    ('КО', 'Второй отдел')
]
codes3 = ['КОМП', 'КОТ', 'КАР', 'ББ']
expected3 = ['Третий отдел', 'Второй отдел', 'Первый отдел', None]

result3 = solve(rules3, codes3)

print("\nПроверка 03")
print("Ожидалось:", expected3)
print("Получилось:", result3)
print("Совпадает:", expected3 == result3)
