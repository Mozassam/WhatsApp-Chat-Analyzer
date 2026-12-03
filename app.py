import streamlit as st
import preprocessor, helper
import matplotlib.pyplot as plt
import seaborn as sns

st.sidebar.title("WhatsApp Chat Analyzer")

uploaded_files = st.sidebar.file_uploader("Upload data")
if uploaded_files is not None:
    bytes_data = uploaded_files.getvalue()
    data = bytes_data.decode("utf-8")
    df = preprocessor.preprocess(data)


    # Unique users
    user_list = df['user'].unique().tolist()


    user_list.remove('group_notification')
    user_list.sort()
    user_list.insert(0,"Overall")
    selected_user = st.sidebar.selectbox("Show analysis wrt : ", user_list)

    if st.sidebar.button("Show Analysis"):
        num_messages, words, total_media, no_of_urls = helper.fetch_stats(selected_user,df)
        st.title("Top Statistics")
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.header("Total no of Messages")
            st.title(num_messages)

        with col2:
            st.header("Total no of words")
            st.title(words) 

        with col3:
            st.header("Media Shared: ")
            st.title(total_media)

        with col4:
            st.header("URLs Shared: ")
            st.title(no_of_urls)

        # Timeline

        # monthly timeline
        st.title("Monthly Timeline")
        timeline = helper.monthly_timeline(selected_user,df)
        fig, ax = plt.subplots()
        ax.plot(timeline['time'],timeline['message'], color = 'red')
        plt.xticks(rotation ='vertical')
        st.pyplot(fig)

        # daily timeline
        st.title("Daily Timeline")
        daily_timeline = helper.daily_timeline(selected_user,df)

        fig, ax = plt.subplots()
        plt.plot(daily_timeline['only_date'],daily_timeline['message'],color= 'brown')
        plt.xticks(rotation = 'vertical')
        st.pyplot(fig)

        # Weak Activity
        st.title("Activity Map")
        col1,col2 = st.columns(2)
        with col1:
            weak_activity = helper.weak_activity(selected_user, df)
            st.header("Most Busy Day")
            fig , ax = plt.subplots()
            ax.bar(weak_activity['day_name'],weak_activity['count'],color = 'purple')
            plt.xticks(rotation = 'vertical')
            st.pyplot(fig)

        with col2:
            month_activity = helper.month_activity(selected_user, df)
            st.header("Most Busy Month")
            fig , ax = plt.subplots()
            ax.bar(month_activity['month'],month_activity['count'],color = 'green')
            plt.xticks(rotation = 'vertical')
            st.pyplot(fig)

        # activity heat map
        st.title("Weekly Activity Map")
        user_heatmap = helper.activity_heatmap(selected_user, df)
        fig, ax = plt.subplots()
        ax = sns.heatmap(user_heatmap)
        st.pyplot(fig)
        
        


        # finding the bussiest user in group

        if selected_user == 'Overall':
            st.title("Most Busy Users")

            busy_users, new_df = helper.most_busy_users(df)

            fig, ax = plt.subplots()
            
            col1, col2 = st.columns(2)

            with col1:
                ax.bar(busy_users.index, busy_users.values, color = 'red')
                plt.xticks(rotation = 'vertical')
                st.pyplot(fig)

            with col2:
                st.dataframe(new_df)


        # worldcloud
        st.title("Word Cloud")
        df_wc = helper.create_wordcloud(selected_user, df)
        fig, ax = plt.subplots()
        ax.imshow(df_wc)
        st.pyplot(fig)

        # most common words
        fig, ax = plt.subplots()

        most_common_df = helper.most_common_words(selected_user,df)
        ax.barh(most_common_df[0], most_common_df[1])
        plt.xticks(rotation = 'vertical')
        st.title("Most Common Words")
        st.pyplot(fig)

        # Emoji Analysis 

        st.title("Emojis Used")
        emoji_df = helper.emoji_helper(selected_user,df)
        col1, col2 = st.columns(2)

        with col1:
            st.dataframe(emoji_df)

        with col2:
            fig, ax = plt.subplots()
            ax.pie(emoji_df[1].head(), labels=emoji_df[0].head(),autopct="%0.2f")
            st.pyplot(fig)
        
