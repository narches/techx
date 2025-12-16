#Importing necessary libraries
from textblob import TextBlob




#Function to analyze sentiment of the input text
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
#Main function to run the sentiment analysis program
def main():
    print("")
    print("------------------* BITCHAT *----------------------")
    print("")
    print(" ")
    print("          SENTIMENT ANALYSIS PROGRAM  ")
    print("--------------------------------------------------")
    print("INSTRUCTION:  ")
    print("Enter any sentence, statement, or message.")
    print("BitChat will automatically analyze the text")
    print("")
    print("       Type 'EXIT' to quit the program.  ")
    print("--------------------------------------------------\n")

    #Taking user input
    while True:
        user_text = input("Enter your text: ").strip()
        
        #Validating user input
        if not user_text.strip():
            print("Input cannot be empty.\n")
            continue
        
        #Analyzing sentiment and displaying results
        if user_text.upper() != "EXIT":
            sentiment, polarity = analyze_sentiment(user_text)
            print("")
            print("\n         ANALYSIS RESULT  ")
            print("--------------------------------------------------")
            print(f"     Input Text : {user_text}")
            print(f"     Sentiment  : {sentiment}")
            print(f"     Polarity   : {polarity}")
            print("--------------------------------------------------")
            print("")

        else:
            print("\n   Exiting BitChat Goodbye.")
            return

#Calling the main function
if __name__ == "__main__":
    main()
