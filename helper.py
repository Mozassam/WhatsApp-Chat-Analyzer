from urlextract import URLExtract
import matplotlib.pyplot as plt
from wordcloud import WordCloud
import pandas as pd
from collections import Counter
import emoji
import os

def fetch_stats(selected_user,df):
    # if selected_user == 'Overall':
    #     # no. of msgs 
    #     num_messages = df.shape[0]
    #     #  no of words

    #     words = []
    #     for messages in df['message']:
    #         words.extend(messages.split())
    #     return num_messages, len(words)

    # else:
    #     new_df = df[df['user'] == selected_user ]
    #     num_messages =  new_df.shape[0]
    #     words = []
    #     for messages in new_df['message']:
    #         words.extend(messages.split())
    #     return num_messages, len(words)

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    # fetch the number of messages
    num_messages = df.shape[0]

    # fetch the total number of words
    words = []
    for message in df['message']:
        words.extend(message.split())

    # fetch total no of media
    total_media = df[df['message'] == '<Media omitted>'].shape[0]

    # fetch total url shared

    urls = []
    extractor = URLExtract()
    for message in df['message']:
        urls.extend(extractor.find_urls(message))

    return num_messages, len(words), total_media, len(urls)


def most_busy_users(df):
    busy_users = df['user'].value_counts().head()

    df = round((df['user'].value_counts()/df.shape[0])*100,2).reset_index().rename(columns = {'user' : 'Name', 'count':'percent'})
    return busy_users , df

def create_wordcloud(selected_user,df):
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    stop_words = open(os.path.join(BASE_DIR, 'stop_hinglish.txt'), encoding='utf-8')
    
    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]
        
    temp = df[df['user'] != 'group_notification']
    temp =  temp[temp['message'] != '<Media omitted>']

    def remove_stop_words(message):
        y = []
        for word in message.lower().split():
            if word not in stop_words:
                y.append(word)
        return " ".join(y)

    temp['message'] = temp['message'].apply(remove_stop_words)

    wc = WordCloud(width=500, height=500, min_font_size=10, background_color='white')
    df_wc = wc.generate(temp['message'].str.cat(sep = " "))

    return df_wc



def most_common_words(selected_user,df):
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    stop_words = open(os.path.join(BASE_DIR, 'stop_hinglish.txt'), encoding='utf-8')
    stop_words = stop_words.read().split()

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]
        
    temp = df[df['user'] != 'group_notification']
    temp =  temp[temp['message'] != '<Media omitted>']

    words = []
    for message in temp['message'].dropna():
        for word in message.lower().split():
            if word not in stop_words:
                words.append(word)
    most_common_df = pd.DataFrame(Counter(words).most_common(20))

    return most_common_df


def emoji_helper(selected_user, df):
    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    emojis = []
    for message in df['message']:
        emojis.extend([c for c in message if c in emoji.EMOJI_DATA])
    emoji_df = pd.DataFrame(Counter(emojis).most_common(len(Counter(emojis))))
    return emoji_df

def monthly_timeline(selected_user,df):
    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]
    
    timeline = df.groupby(['year','month','month_num']).count()['message'].reset_index()

    time = []
    for i in range (timeline.shape[0]):
        time.append(timeline['month'][i]+'-'+str(timeline['year'][i]))

    timeline['time'] = time
    return timeline
    
    

def daily_timeline(selected_user,df):
    if selected_user != 'Overall':
        df= df[df['user'] == selected_user]
    
    daily_timeline = df.groupby('only_date').count()['message'].reset_index()

    return daily_timeline

def weak_activity(selected_user, df):
    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]
    daily_activity = df['day_name'].value_counts().reset_index()

    return daily_activity

def month_activity(selected_user, df):
    if selected_user != 'Overall':
            df = df[df['user'] == selected_user]
    month_activity = df['month'].value_counts().reset_index()
    return month_activity

def activity_heatmap(selected_user, df):
    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    user_heatmap = df.pivot_table(index = 'day_name', columns = 'period', values = 'message', aggfunc = 'count').fillna(0)
    return user_heatmap