from flask import Flask, request, jsonify, render_template
from transformers import pipeline

app = Flask(__name__)

# 1. Load the AI model ONCE when the server starts
print("Loading the AI model... (This takes a few seconds)")
sentiment_pipeline = pipeline("sentiment-analysis")

# 2. Serve the webpage
@app.route('/')
def home():
   return render_template('hf.html') 

# 3. The API Endpoint
@app.route('/analyze', methods=['GET'])
def analyze():
    # Get the text from the URL
    text_to_analyze = request.args.get('text')
    
    if not text_to_analyze:
        return jsonify({"error": "No text provided"})

    # Run the text through the Hugging Face model!
    result = sentiment_pipeline(text_to_analyze)[0]
    
    label = result['label']
    score = round(result['score'] * 100, 2)

    return jsonify({
        "status": "success",
        "text": text_to_analyze,
        "sentiment": label,
        "confidence": score
    })

if __name__ == '__main__':
    app.run(debug=True, port=5001)