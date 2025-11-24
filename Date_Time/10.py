from datetime import datetime as dt
# date1 = '2020, 2, 25'
# date2 = '2020, 9, 17'
# d1 = datetime.strptime(date1, "%Y/%m/%d")
# d2= datetime.strptime(date2, "%Y/%m/%d")
# a = d2 - d1
# print(a.days)

a = ( dt.strptime('2020/9/17',"%Y/%m/%d") - dt.strptime('2020/2/25',"%Y/%m/%d")).days
print(a)
