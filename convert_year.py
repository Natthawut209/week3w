# พ.ศ. = 2568
# ค.ศ. = 2025
# ต่างการ 543

# year = input('enter your birth year(ปี พ.ศ.): ')
# year = int(year)
year = int(input('enter your birth year(ปี พ.ศ.): '))
year -= 543 ## year = y - y - 543
print(f'พ.ศ.{year+543} = ค.ศ.{year}')