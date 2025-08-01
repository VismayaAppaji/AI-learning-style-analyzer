import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import pickle

# Load data
df = pd.read_csv('data/dataset.csv')
X = df.drop('label', axis=1)
y = df['label']

# Split & train
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
model = RandomForestClassifier()
model.fit(X_train, y_train)

# Save model
with open('model/learning_model.pkl', 'wb') as f:
    pickle.dump(model, f)

print("✅ Model trained and saved as model/learning_model.pkl")
