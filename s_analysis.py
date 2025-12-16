
# from textblob import TextBlob

# def analyze_sentiment(text):
#     analysis = TextBlob(text)
#     polarity = analysis.sentiment.polarity

#     if polarity > 0:
#         sentiment = "Positive"
#     elif polarity < 0:
#         sentiment = "Negative"
#     else:
#         sentiment = "Neutral"

#     return sentiment, round(polarity, 3)

# print("SENTIMENT ANALYSIS PROGRAM")
# print("--------------------------------------------------")
# print("INSTRUCTION:")
# print("Enter any sentence, statement, or message.")
# print("BitChat will automatically analyze the text")
# print("and infer the underlying sentiment.")
# print("You do NOT need to explicitly state an emotion.")
# print("--------------------------------------------------\n")

# # ---- USER INPUT ----
# user_text = input("Enter your text: ")

# sentiment, polarity = analyze_sentiment(user_text)
# print("")
# print("\nANALYSIS RESULT")
# print("--------------------------------------------------")
# print(f"Input Text : {user_text}")
# print(f"Sentiment  : {sentiment}")
# print(f"Polarity   : {polarity}")
# print("--------------------------------------------------")


# if __name__ == "__main__":
#     main()

from textblob import TextBlob

def analyze_sentiment(text):
    analysis = TextBlob(text)
    polarity = analysis.sentiment.polarity

    if polarity > 0:
        sentiment = "Positive"
    elif polarity < 0:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    return sentiment, round(polarity, 3)

def main():
    print("SENTIMENT ANALYSIS PROGRAM")
    print("--------------------------------------------------")
    print("INSTRUCTION:")
    print("Enter any sentence, statement, or message.")
    print("BitChat will automatically analyze the text")
    print("and infer the underlying sentiment.")
    print("You do NOT need to explicitly state an emotion.")
    print("--------------------------------------------------\n")

    user_text = input("Enter your text: ")

    sentiment, polarity = analyze_sentiment(user_text)

    print("\nANALYSIS RESULT")
    print("--------------------------------------------------")
    print(f"Input Text : {user_text}")
    print(f"Sentiment  : {sentiment}")
    print(f"Polarity   : {polarity}")
    print("--------------------------------------------------")

if __name__ == "__main__":
    main()
