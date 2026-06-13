from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

def detect_emotion(text):
    analyzer = SentimentIntensityAnalyzer()
    score = analyzer.polarity_scores(text)["compound"]
    
    if score >= 0.5:
        return "Happy"
    elif score >= 0.1:
        return "Calm"
    elif score >= -0.1:
        return "Neutral"
    elif score >= -0.5:
        return "Sad"
    else:
        return "Angry"

# Test it
if __name__ == "__main__":
    tests = [
        "I feel absolutely amazing and full of joy!",
        "Today was okay, nothing special",
        "I am so frustrated and angry right now",
        "Feeling a bit low and tired",
        "Just chilling, pretty relaxed"
    ]
    for t in tests:
        print(f"{detect_emotion(t):10} → {t}")