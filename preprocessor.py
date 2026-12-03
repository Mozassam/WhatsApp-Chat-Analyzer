import re
import pandas as pd

def preprocess(data):
    pattern = r'\d{1,2}/\d{1,2}/\d{2},\s*\d{1,2}:\d{2}\s*[ap]m\s*-\s*'

    messages = re.split(pattern, data)[1:]

    dates = re.findall(pattern, data, flags=re.IGNORECASE)
    dates = [date.replace('\u202f', ' ') for date in dates]

    df = pd.DataFrame({'user_message': messages,'message_dates':dates})

    # convert message_date type
    df['message_dates'] = pd.to_datetime(
        df['message_dates'],
        format='%d/%m/%y, %I:%M %p - '
    )

    df.rename(columns={'message_dates': 'date'}, inplace=True)

    

    users = []
    messages = []

    pattern = re.compile(r'^(.+?):\s(.*)$')

    for message in df['user_message']:
        if not isinstance(message, str):
            users.append('group_notification')
            messages.append('')
            continue

        match = pattern.match(message)

        if match:
            users.append(match.group(1))
            messages.append(match.group(2))
        else:
            users.append('group_notification')
            messages.append(message)
    df['user'] = users
    df['message'] = messages
    df = df.drop(columns = {'user_message'})

    df['year']=df['date'].dt.year
    df['month'] = df['date'].dt.month_name()
    df['month_num'] = df['date'].dt.month
    df['day'] = df['date'].dt.day
    df['hour'] = df['date'].dt.hour
    df['min'] = df['date'].dt.minute
    df['only_date'] = df['date'].dt.date
    df['day_name'] = df['date'].dt.day_name()

    period = []
    for hour in df[['day_name', 'hour']]['hour']:
        if hour == 23:
            period.append(str(hour) + "-" + str('00'))
        elif hour == 0:
            period.append(str('00') + "-" + str(hour + 1))
        else:
            period.append(str(hour) + "-" + str(hour + 1))
    df['period'] = period
    return df