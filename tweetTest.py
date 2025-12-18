import tweepy
import os
from dotenv import load_dotenv

load_dotenv()

def crear_tweet(texto):
    client = tweepy.Client(
        consumer_key=os.getenv("X_API_KEY"),
        consumer_secret=os.getenv("X_API_SECRET"),
        access_token=os.getenv("X_ACCESS_TOKEN"),
        access_token_secret=os.getenv("X_ACCESS_TOKEN_SECRET"),
        bearer_token=os.getenv("X_BEARER_TOKEN"),
    )

    client.create_tweet(
        text=texto,
        user_auth=True
    )
   
    return None
