def find_common_participants(first_list, second_list, separator=','):
    first_set = set(first_list.split(separator))
    second_set = set(second_list.split(separator))
    common = sorted(first_set & second_set)
    return common


participants_first_group = "Иванов|Петров|Сидоров"
participants_second_group = "Петров|Сидоров|Смирнов"

print (find_common_participants(participants_first_group, participants_second_group, '|'))
