from datetime import datetime, timedelta
date = datetime(2020, 3, 22, 10, 0, 0)

a = date + timedelta(weeks=1)
print(a)

