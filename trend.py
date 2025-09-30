import tweepy
import pandas as pd
import matplotlib.pyplot as plt

# -------------------------------
# 1. Authenticate with Twitter API
# -------------------------------
API_KEY = "your_api_key"
API_SECRET = "your_api_secret"
ACCESS_TOKEN = "your_access_token"
ACCESS_SECRET = "your_access_secret"

auth = tweepy.OAuth1UserHandler(API_KEY, API_SECRET, ACCESS_TOKEN, ACCESS_SECRET)
api = tweepy.API(auth)

# -------------------------------
# 2. Get trending topics (example: Worldwide = 1, Nepal = 23424911)
# -------------------------------
WOE_ID = 23424911   # Nepal's Where On Earth ID
trends = api.get_place_trends(WOE_ID)

# -------------------------------
# 3. Process data into DataFrame
# -------------------------------
trend_data = trends[0]["trends"]
df = pd.DataFrame(trend_data)

# Select only top 10 trends
df_top10 = df.head(10)

# -------------------------------
# 4. Display top trends
# -------------------------------
print("Top 10 Trending Topics in Nepal:")
print(df_top10[["name", "tweet_volume"]])

# -------------------------------
# 5. Plot graph
# -------------------------------
plt.figure(figsize=(10,6))
plt.barh(df_top10["name"], df_top10["tweet_volume"].fillna(0), color="skyblue")
plt.xlabel("Tweet Volume")
plt.ylabel("Trend")
plt.title("Top 10 Twitter Trends in Nepal")
plt.gca().invert_yaxis()
plt.show()
