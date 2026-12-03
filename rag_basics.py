from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# 1. Our "Knowledge Base" (Imagine this is a company PDF)
knowledge_base = [
    "Yisa is the founder of the AI Cloud Academy.",
    "The Academy teaches Python, Machine Learning, and AWS.",
    "Yisa's favorite AI model is the Transformer architecture.",
    "The Academy server is hosted on AWS EC2 in the eu-north-1 region.",
    "To contact support, email support@aicloudacademy.com."
]

# 2. The User's Question
question = "Who is the founder of the academy?"

print(f"User Question: {question}")

# 3. Convert the text to numbers (Vectorization)
# TF-IDF looks at how important a word is to a document
vectorizer = TfidfVectorizer()

# We fit the vectorizer on the knowledge base + the question
all_text = knowledge_base + [question]
tfidf_matrix = vectorizer.fit_transform(all_text)

# 4. Split the matrix back into the knowledge base and the question
kb_vectors = tfidf_matrix[:-1] # Everything except the last item
question_vector = tfidf_matrix[-1] # Just the last item (the question)

# 5. Calculate the similarity (How mathematically close is the question to each sentence?)
similarities = cosine_similarity(question_vector, kb_vectors).flatten()

# 6. Find the best matching sentence!
best_match_index = similarities.argmax()
best_answer = knowledge_base[best_match_index]
highest_score = similarities[best_match_index]

print("\n--- RAG Search Results ---")
print(f"Best matching sentence found: '{best_answer}'")
print(f"Similarity Score: {highest_score * 100:.2f}%")

if highest_score > 0.3:
    print("\n✅ Context found! We can pass this sentence to an LLM to generate an answer.")
else:
    print("\n❌ I don't know the answer to that.")