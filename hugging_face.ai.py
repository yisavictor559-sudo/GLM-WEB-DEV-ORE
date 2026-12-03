from transformers import pipeline

print("Loading the AI model... (This takes a few seconds)")
sentiment_pipeline = pipeline("sentiment-analysis")

sentences = [
    "I absolutely love learning AI, this is amazing!",
    "This is the worst day of my life, I am so sad.",
    "The weather today is okay, nothing special."
]

print("\n--- AI Sentiment Analysis ---")

for text in sentences:
    result = sentiment_pipeline(text)[0]
    label = result['label']
    score = result['score'] * 100
    print(f"\nText: '{text}'")
    print(f"AI thinks this is: {label} (Confidence: {score:.2f}%)")