from datetime import datetime,timedelta
date = datetime(2020, 2, 25).date()

a = date +timedelta(weeks=16)
print(a)