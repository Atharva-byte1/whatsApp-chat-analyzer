import streamlit as st
from plotly.express import timeline

import preprocessor, helper
import matplotlib.pyplot as plt
import plotly.express as px
import pandas as pd
st.sidebar.title('WhatsApp Chat Analyzer')
uploaded_file = st.sidebar.file_uploader("Choose a file")
if uploaded_file is not None:
    bytes_data = uploaded_file.getvalue()
    data = bytes_data.decode("utf-8")
    df = preprocessor.preprocess(data)




    # fetch unique user
    user_list = df['user'].unique().tolist()
    user_list.remove('group_notification')
    user_list.sort()
    user_list.insert(0,"Overall")


    selected_user = st.sidebar.selectbox("Show analysis with respect to users",user_list)


    if st.sidebar.button("Show Analyze"):
        #stats Area
        num_messages, words, num_media_messages, num_links = helper.fetch_stats(selected_user,df)

        st.title("Top Statistics")
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.header("Total Messages")
            st.title(num_messages)
        with col2:
            st.header("Total Words")
            st.title(words)
        with col3:
            st.header("Total Media Messages")
            st.title(num_media_messages)
        with col4:
            st.header("Total Links")
            st.title(num_links)

        # monthly timeline
        st.title("Monthly Timeline")
        timeline = helper.monthly_timeline(selected_user, df)

        fig, ax = plt.subplots()
        ax.plot(timeline['time'], timeline['messages'])
        plt.xticks(rotation='vertical')

        st.pyplot(fig)

        # daily timeline
        st.title("Daily Timeline")

        daily_timeline = helper.daily_timeline(selected_user, df)

        fig, ax = plt.subplots()
        ax.plot(daily_timeline['only_date'], daily_timeline['messages'])
        plt.xticks(rotation='vertical')

        st.pyplot(fig)

        #fidning the busiest user in the group
        if selected_user == "Overall":
            st.title("Most Busy Users")
            x, new_df = helper.most_busy_users(df)
            fig, ax = plt.subplots()

            col1, col2 = st.columns(2)

            with col1:
                ax.bar(x.index, x.values)
                plt.xticks(rotation=90)
                st.pyplot(fig)

            with col2:
                st.dataframe(new_df)

        # Top Words Analysis
        st.title("Top 20 Most Frequent Words")

        top_words_df = helper.top_words(selected_user, df)

        fig, ax = plt.subplots()
        ax.barh(top_words_df['Word'], top_words_df['Count'])
        ax.set_xlabel("Frequency")
        ax.set_ylabel("Words")

        st.pyplot(fig)

        # ================== EMOJI ANALYSIS ==================
        emoji_df = helper.emoji_helper(selected_user, df)

        st.title("Emoji Analysis")

        col1, col2 = st.columns(2)

        with col1:
            st.dataframe(emoji_df.head(10))  # show top 10 in table

        with col2:
            # ✅ Take top 5 emojis only (important for pie chart)
            pie_df = emoji_df.head(5)

            fig = px.pie(
                pie_df,
                values='Count',
                names='Emoji',
                title='Top 5 Emojis Used'
            )

            st.plotly_chart(fig, use_container_width=True)
