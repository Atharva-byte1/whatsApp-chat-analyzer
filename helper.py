from urlextract import URLExtract
from sklearn.feature_extraction.text import CountVectorizer
import pandas as pd
import emoji
from collections import Counter
extract = URLExtract()

def fetch_stats(selected_user,df):
    if selected_user != "Overall":
        df = df[df['user'] == selected_user]
     #fetch the number of messages
    num_messages = df.shape[0]
    #fetch the total number of words
    words = []
    for messages in df['messages']:
        words.extend(messages.split())


    #fetch number of media messages
    num_media_messages = df[df['messages'] == '<Media omitted>\n'].shape[0]


    #fetch number of links shared
    links = []
    for messages in df['messages']:
        links.extend(extract.find_urls(messages))


    return num_messages, len(words), num_media_messages, len(links)

def most_busy_users(df):
    x = df['user'].value_counts().head()
    df = round((df['user'].value_counts() / df.shape[0]) * 100, 2).reset_index().rename(
        columns={'user': 'name', 'count': 'percentage'})
    return x,df

def top_words(selected_user, df):

    # filter user
    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    # remove group notifications and media messages
    temp = df[df['user'] != 'group_notification']
    temp = temp[temp['messages'] != '<Media omitted>\n']

    # text data
    messages = temp['messages']

    # CountVectorizer
    cv = CountVectorizer(stop_words='english')
    X = cv.fit_transform(messages)

    # word frequency
    word_freq = pd.DataFrame({
        'Word': cv.get_feature_names_out(),
        'Count': X.toarray().sum(axis=0)
    })

    # return top 20
    return word_freq.sort_values(by='Count', ascending=False).head(20)

def emoji_helper(selected_user, df):
    # filter user
    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    emoji_list = []

    for message in df['messages']:
        for char in message:
            if char in emoji.EMOJI_DATA:
                emoji_list.append(char)

    emoji_df = pd.DataFrame(
        Counter(emoji_list).most_common(),
        columns=['Emoji', 'Count']
    )

    return emoji_df

def monthly_timeline(selected_user, df):
    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    timeline = df.groupby(
        ['year', 'month_num', 'month']
    ).count()['messages'].reset_index()

    # ✅ ADD time column to DataFrame
    timeline['time'] = timeline['month'] + "-" + timeline['year'].astype(str)

    return timeline

def daily_timeline(selected_user, df):
    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    daily_timeline = (
        df.groupby('only_date')
        .count()['messages']
        .reset_index()
        .sort_values('only_date')
    )

    return daily_timeline

