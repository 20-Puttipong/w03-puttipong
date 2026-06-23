# เรียงลำดับ
score = [10,12,1,154,9,5,4,44,4,5]
score_copy = score.copy()
# score_copy.sort(reverse=True)
# score_copy.sort(reverse=False)
score_copy.sort()
# print(score_copy)
#การหาตำแหน่งของเลข 
if 9 in score_copy:
    position = score_copy.index(9)
    # print("มีเลข 9 อยู่ในตำแหน่งที่ : ",position)

#การนับจำนวนเลขที่ซ้ำกัน
count_4 = score_copy.count(4)
# print(count_4)


number = [1,2,3,4,5,6,7,8,9,10]
num_copy = number.copy()
number.reverse()
num_copy.sort(reverse=True)
print(id(number))
print(id(num_copy))