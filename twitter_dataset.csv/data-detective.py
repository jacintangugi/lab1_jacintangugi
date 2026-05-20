import csv
import sys
import os

def load_raw_data(filename):
    """
    Loads the CSV file into a list of dictionaries exactly as it is (messy).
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
    """
    QUEST 2: Loop through the list to find the tweet with the highest Likes.
    Does not use the max() function.
    """
    print("=" * 50)
    print("QUEST 2: The Viral Post")
    print("=" * 50)

    viral_tweet = tweets[0]
    max_likes = int(tweets[0]['Likes'])

    for i in range(1, len(tweets)):
        current_likes = int(tweets[i]['Likes'])
        if current_likes > max_likes:
            max_likes = current_likes
            viral_tweet = tweets[i]

    print(f"Username : {viral_tweet['Username']}")
    print(f"Likes    : {max_likes}")
    print(f"Tweet    : {viral_tweet['Text'][:120]}\n")


def custom_sort_by_likes(tweets):
    """
    QUEST 3: Selection Sort to order tweets by Likes highest to lowest.
    Does not use .sort() or sorted().
    """
    print("=" * 50)
    print("QUEST 3: Top 10 Most Liked Tweets")
    print("=" * 50)

    sortable = list(tweets)
    n = len(sortable)

    for i in range(n):
        max_index = i
        for j in range(i + 1, n):
            if int(sortable[j]['Likes']) > int(sortable[max_index]['Likes']):
                max_index = j
        if max_index != i:
            sortable[i], sortable[max_index] = sortable[max_index], sortable[i]

    top_10 = sortable[:10]
    for rank in range(len(top_10)):
        username = top_10[rank]['Username']
        likes = top_10[rank]['Likes']
        text = top_10[rank]['Text'][:50]
        print(f"{rank+1}. @{username} | Likes: {likes} | {text}...")
    print()
    return sortable


def search_tweets(tweets, keyword):
    """
    QUEST 4: Search for a keyword and extract matching tweets into a new list.
    """
    print("=" * 50)
    print("QUEST 4: The Content Filter")
    print("=" * 50)

    matches = []

    for tweet in tweets:
        if keyword.lower() in tweet['Text'].lower():
            matches.append(tweet)

    print(f"Keyword: '{keyword}'")
    print(f"Matches found: {len(matches)}\n")

    if len(matches) == 0:
        print("No tweets matched your search.\n")
        return matches

    for i in range(len(matches[:10])):
        username = matches[i]['Username']
        likes = matches[i]['Likes']
        text = matches[i]['Text'][:80]
        print(f"[{i+1}] @{username} | Likes: {likes}")
        print(f"     {text}\n")

    return matches


if __name__ == "__main__":
    dataset = load_raw_data("twitter_data.csv")
    print(f"Loaded {len(dataset)} raw tweets.\n")
    clean_dataset = clean_data(dataset)
    find_viral_tweet(clean_dataset)
    sorted_dataset = custom_sort_by_likes(clean_dataset)
    keyword = input("Enter a keyword to search: ")
    search_tweets(clean_dataset, keyword)