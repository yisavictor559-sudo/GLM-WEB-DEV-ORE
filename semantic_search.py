from sentence_transformers import SentenceTransformer, util

# 1. Load a pre-trained AI model (This will download a small model file ~90MB)
print("Loading AI model...")
model = SentenceTransformer('all-MiniLM-L6-v2')

# 2. Our Knowledge Base
sentences = [
    "The cat sits outside",
    "A dog is playing in the park",
    "The weather is lovely today",
    "It's so sunny outside!",
    "He drove to the stadium"
]

# 3. Convert sentences to embeddings (Vectors)
print("Encoding sentences...")
embeddings = model.encode(sentences)

# 4. The Query
query = "What is the weather like today?"
print(f"\nQuery: {query}")

# 5. Encode the query and compare it to the sentences
query_embedding = model.encode(query)
cosine_scores = util.cos_sim(query_embedding, embeddings)[0]

# 6. Print the results
print("\n--- Semantic Search Results ---")
for i in range(len(sentences)):
    print(f"Score: {cosine_scores[i]:.4f} | Sentence: {sentences[i]}")