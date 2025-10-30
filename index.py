def check_num():
  num =input('Введите положительное целое число или # для выхода ')
  if num == '#':
    return
  try:
    val = int(num)
    if val <= 0:
      print(f'{num} не является положительным целым числом')
      check_num()
  except ValueError:
    print(f'{num} не является положительным целым числом')
    check_num()

check_num()

print('Все отлично отработало')