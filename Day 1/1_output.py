from pathlib import Path

p = Path('1_input')
inp = p.read_text()
inp_list = [int(x) for x in inp.split("\n")[:-1]]
unq_dict = {}

for x in inp_list:
    if (x in unq_dict):
        unq_dict[x] += 1
    else:
        unq_dict.update({x:1})

asc_unq_dict = {k: v for k, v in sorted(unq_dict.items(), key=lambda item: item[1])}

part_one_ans = 1
part_two_ans = 1

#==================================================================#
#                        PART ONE                                  #
#==================================================================#
for x in list(asc_unq_dict)[-3:]:                                  #
    part_one_ans *= x                                              #
print(part_one_ans)                                                #
#==================================================================#

#==================================================================#
#                        PART TWO                                  #
#==================================================================#
for x in list(asc_unq_dict)[:3]:                                   #
     part_two_ans *= x                                             #
print(part_two_ans)                                                #
#==================================================================#

