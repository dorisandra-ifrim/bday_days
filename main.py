import datetime, bday_messages

today = datetime.date.today()

next_birthday = datetime.date(2027, 4, 22)

birthday = datetime.date(2006, 4, 22);

days_away = next_birthday - today

time_passed = today - birthday

if today == next_birthday:
    print(bday_messages.random_message)
else:
    print(f'My next birthday is {days_away.days} days away!')

print(f'I have been alive for {time_passed.days} days!')

