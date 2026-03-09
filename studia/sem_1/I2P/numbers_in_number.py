number = [x for x in input()]
sub_numbers = {}

for i in range(len(number)):
    for j in range(i + 1, len(number) + 1):
        sub_number = ''.join(number[i : j])
        if sub_number not in sub_numbers:
            sub_numbers[sub_number] = 0
        sub_numbers[sub_number] += 1

for digits_num in range(1, len(number) + 1):
    current_nums = []
    for num in sub_numbers:
        if len(num) == digits_num:
            current_nums.append(num)
    biggest_occurence_num = 1
    for num in current_nums:
        if sub_numbers[num] > biggest_occurence_num:
            biggest_occurence_num = sub_numbers[num]
    for num in current_nums[:]:
        if sub_numbers[num] != biggest_occurence_num:
            current_nums.remove(num)
    current_nums.sort()
    print(current_nums[0])