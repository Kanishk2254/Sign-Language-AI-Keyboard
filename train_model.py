import pickle
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# Load data
with open('data.p', 'rb') as f:
    data_dict = pickle.load(f)

X = np.asarray(data_dict['data'])
y = np.asarray(data_dict['labels'])

# Split
x_train, x_test, y_train, y_test = train_test_split(X, y, test_size=0.2, shuffle=True, stratify=y)

# Train model
print(f"Training on {len(np.unique(y))} classes...")
model = RandomForestClassifier(n_estimators=100, min_samples_split=2)
model.fit(x_train, y_train)

# Test
y_predict = model.predict(x_test)
score = accuracy_score(y_predict, y_test)
print(f"Model Accuracy: {score * 100:.2f}%")

# Save model
with open('model.p', 'wb') as f:
    pickle.dump({'model': model}, f)
print("Model saved as model.p")