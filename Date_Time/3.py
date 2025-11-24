from datetime import datetime, timedelta
date = datetime(2020, 2, 25)
a = date - timedelta(weeks=1)
print(a)