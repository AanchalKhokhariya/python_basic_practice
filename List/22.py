list1 = ["a", "b", ["c", ["d", "e", ["f", "g"], "k"], "l"], "m", "n"]
sub_list = ["h", "i", "j"]
for i in list1:
    list1[2][1][2].insert(2,sub_list)
print(list1)