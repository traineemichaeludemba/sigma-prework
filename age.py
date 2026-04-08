from datetime import datetime, date

date_ = input("Please input a date in the formate dd-mm-yyyy. ")

date_ = date(int(date_[6::]), int(date_[3:5]), int(date_[:2]))

now = date.today()

print(f"The age between {date_} and {now} is {now.year - date_.year - (now.month < date_.month)}.")