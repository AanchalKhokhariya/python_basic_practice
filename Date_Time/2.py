from datetime import datetime
date = "12/06/2021 09:15:32"

a = datetime.strptime(date, "%d/%m/%Y %H:%M:%S")
print(a)