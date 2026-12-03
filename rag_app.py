from flask import Flask, request, jsonify, render_template
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)

# 1. The Knowledge Base (Imagine this is a company PDF)
knowledge_base = [
    "Yisa is the founder and CEO of the AI Cloud Academy.",
    "The Academy teaches Python, Machine Learning, and AWS Cloud Computing.",
    "The Academy's main server is hosted on AWS EC2 in the eu-north-1 (Stockholm) region.",
    "To contact support, email support@aicloudacademy.com.",
    "The next cohort for the AI Bootcamp starts on January 15th, 2026.",
    "Yisa's favorite AI architecture is the Transformer, which powers ChatGPT."
]

# 2. Setup the Vectorizer
vectorizer = TfidfVectorizer()
# We fit the vectorizer on our knowledge base once when the server starts
tfidf_matrix = vectorizer.fit_transform(knowledge_base)

@app.route('/')
def home():
    return render_template('rag.html')

@app.route('/ask', methods=['GET'])
def ask():
    question = request.args.get('question')
    
    if not question:
        return jsonify({"error": "No question provided"})

    # 3. Convert the user's question to a vector
    question_vector = vectorizer.transform([question])

    # 4. Calculate similarity between the question and the knowledge base
    similarities = cosine_similarity(question_vector, tfidf_matrix).flatten()

    # 5. Find the best answer
    best_match_index = similarities.argmax()
    best_answer = knowledge_base[best_match_index]
    highest_score = similarities[best_match_index]

    # 6. If the score is too low, the AI doesn't know the answer
    if highest_score > 0.2:
        final_answer = best_answer
        status = "success"
    else:
        final_answer = "I'm sorry, I don't have information about that in my database."
        status = "not_found"

    return jsonify({
        "status": status,
        "answer": final_answer,
        "confidence": round(highest_score * 100, 2)
    })

if __name__ == '__main__':
    app.run(debug=True, port=5002)