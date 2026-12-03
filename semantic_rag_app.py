from flask import Flask, request, jsonify, render_template
from sentence_transformers import SentenceTransformer, util

app = Flask(__name__)

# 1. Load the AI model
print("Loading Semantic AI Model...")
model = SentenceTransformer('all-MiniLM-L6-v2')

# 2. Our Knowledge Base
knowledge_base = [
    "Yisa is the founder and CEO of the AI Cloud Academy.",
    "The Academy teaches Python, Machine Learning, and AWS Cloud Computing.",
    "The Academy's main server is hosted on AWS EC2 in the eu-north-1 (Stockholm) region.",
    "To contact support, email support@aicloudacademy.com.",
    "The next cohort for the AI Bootcamp starts on January 15th, 2026.",
    "Yisa's favorite AI architecture is the Transformer, which powers ChatGPT."
]

# 3. Pre-compute the embeddings for the knowledge base
print("Encoding knowledge base...")
kb_embeddings = model.encode(knowledge_base)

@app.route('/')
def home():
    return render_template('semantic_rag.html')

@app.route('/ask', methods=['GET'])
def ask():
    question = request.args.get('question')
    
    if not question:
        return jsonify({"error": "No question provided"})

    # 4. Encode the user's question
    question_embedding = model.encode(question)

    # 5. Calculate similarity using Semantic Search
    cosine_scores = util.cos_sim(question_embedding, kb_embeddings)[0]

    # 6. Find the best match
    best_match_index = cosine_scores.argmax()
    best_answer = knowledge_base[best_match_index]
    highest_score = cosine_scores[best_match_index].item()

    # 7. Threshold check
    if highest_score > 0.3: # Semantic models usually have slightly lower raw scores than TF-IDF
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
    app.run(debug=True, port=5003)