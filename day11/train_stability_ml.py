# Lesson 11: Protein Feature Engineering & Random Forces Stability Classifier


import pandas as pd
from Bio.SeqUtils.ProtParam import ProteinAnalysis
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score


def extract_features(seq):
    analyzer = ProteinAnalysis(seq)
    return {
        "MW": analyzer.molecular_weight(),
        "pI": analyzer.isoelectric_point(),
        "Instability": analyzer.instability_index(),
        "GRAVY": analyzer.gravy(),
        "Proline_count": seq.count("P"),
        "Cysteine_Count": seq.count("C"),
        "Aromatic_Frac": analyzer.aromaticity()
    }


# 1. Load dataset and extract numerical features from sequences
df = pd.read_csv("day11/thermostability_data.csv")
feature_rows = [extract_features(seq) for seq in df["Sequence"]]
X = pd.DataFrame(feature_rows)
y = df["Thermostable"]


# 2. split into training (75%) and testing (25%) sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)


# 3. Train a Random Forest Machine Learning model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)


# 4. Evaluate accuracy on unseen test variants
preds = model.predict(X_test)
acc = accuracy_score(y_test, preds)
print(f"Test Set Accuracy: {acc * 100:.1f}%")


# 5. Predict stability of a brand-new unseen variant
new_seq = df["Sequence"].iloc[-1]
new_features = pd.DataFrame([extract_features(new_seq)])
prob = model.predict_proba(new_features)[0][1]
print(f"Predicted Thermostability Probabillity for New Variant: {prob * 100:.1f}%")
