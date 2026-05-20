import csv
import sys
import os

def load_raw_data(filename):
    """
    Loads the CSV file into a list of dictionaries.
    """
    if not os.path.exists(filename):
        print(f"Error: The file '{filename}' was not found.")
        sys.exit(1)
    raw_tweets = []
    with open(filename, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            raw_tweets.append(row)
    return raw_tweets


def clean_data(tweets):
    """
    QUEST 1: Handle missing fields.
    - Remove tweets with missing Text
    - Replace empty Likes or Retweets with 0
    """
    cleaned = []
    removed_count = 0
    fixed_count = 0

    for tweet in tweets:
        if not tweet['Text'].strip():
            removed_count += 1
            continue
        if not tweet['Likes'].strip():
            tweet['Likes'] = '0'
            fixed_count += 1
        if not tweet['Retweets'].strip():
            tweet['Retweets'] = '0'
            fixed_count += 1
        cleaned.append(tweet)

    print(f"Rows removed (missing Text): {removed_count}")
    print(f"Fields fixed (Likes/Retweets): {fixed_count}")
    print(f"Clean tweets remaining: {len(cleaned)}\n")
    return cleaned


def find_viral_tweet(tweets):
    """ QUEST 2 """
    pass


def custom_sort_by_likes(tweets):
    """ QUEST 3 """
    pass


def search_tweets(tweets, keyword):
    """ QUEST 4 """
    pass


if __name__ == "__main__":
    dataset = load_raw_data("twitter_data.csv")
    print(f"Loaded {len(dataset)} raw tweets.\n")
    clean_dataset = clean_data(dataset)