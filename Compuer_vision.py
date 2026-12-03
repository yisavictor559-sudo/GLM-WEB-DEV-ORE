from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score

# 1. Load the images
# This dataset contains thousands of 8x8 pixel images of handwritten numbers
digits = load_digits()
X = digits.data   # The pixel numbers
y = digits.target # The actual numbers (0-9)

print(f"Total images: {len(X)}")
print(f"Each image is made of {len(X[0])} pixels (8x8 grid)")

# 2. Split the data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 3. Train a Neural Network (Just like yesterday!)
# We give it 50 neurons to figure out the complex pixel patterns
model = MLPClassifier(hidden_layer_sizes=(50,), max_iter=1000, random_state=42)

print("\nTraining the AI to recognize images... (This might take 3-5 seconds)")
model.fit(X_train, y_train)

# 4. Test it
predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)
print(f"\nModel Accuracy: {accuracy * 100:.2f}%")

# 5. Let's test it on a SINGLE image from the test set
# Look at the first image in the test set. What do the pixels look like?
print("\n--- Testing a single image ---")
print(f"True Number: {y_test[0]}")

# The AI predicts based on the 64 pixel values
single_prediction = model.predict([X_test[0]])[0]
print(f"AI Prediction: {single_prediction}")