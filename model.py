import re
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import FunctionTransformer
from sklearn.feature_extraction.text import TfidfVectorizer
from scipy.sparse import hstack
import numpy as np

# ── Feature extraction ────────────────────────────────────────────────────────

PHISHING_KEYWORDS = [
    "urgent", "verify", "suspended", "claim", "prize", "winner", "password",
    "click here", "limited", "act now", "confirm", "update", "security alert",
    "unauthorized", "validate", "expire", "free", "congratulations",
]

def extract_manual_features(texts):
    rows = []
    for text in texts:
        lower = text.lower()
        rows.append([
            len(re.findall(r"https?://\S+", text)),          # url_count
            int(bool(re.search(r"https?://", text))),        # has_url
            int(any(kw in lower for kw in PHISHING_KEYWORDS)),  # has_phishing_kw
            sum(lower.count(kw) for kw in PHISHING_KEYWORDS),   # kw_frequency
            int(bool(re.search(r"https?://(?!www\.(google|amazon|microsoft|apple|netflix|github|paypal)\.\w+)\S+", text))),  # suspicious_url
            text.count("!"),                                  # exclamation_count
            int(text != text.lower() and text != text.upper() and
                sum(1 for c in text if c.isupper()) / max(len(text), 1) > 0.2),  # high_caps_ratio
        ])
    return np.array(rows, dtype=float)

# ── Load data ─────────────────────────────────────────────────────────────────

df = pd.read_csv("emails.csv")
X_text, y = df["text"].tolist(), df["label"].values

X_train_txt, X_test_txt, y_train, y_test = train_test_split(
    X_text, y, test_size=0.25, random_state=42, stratify=y
)

# ── Build combined feature matrix ─────────────────────────────────────────────

tfidf = TfidfVectorizer(ngram_range=(1, 2), max_features=500, sublinear_tf=True)
X_train_tfidf = tfidf.fit_transform(X_train_txt)
X_test_tfidf  = tfidf.transform(X_test_txt)

X_train = hstack([X_train_tfidf, extract_manual_features(X_train_txt)])
X_test  = hstack([X_test_tfidf,  extract_manual_features(X_test_txt)])

# ── Train ─────────────────────────────────────────────────────────────────────

clf = RandomForestClassifier(n_estimators=100, random_state=42)
clf.fit(X_train, y_train)

# ── Evaluate ──────────────────────────────────────────────────────────────────

y_pred = clf.predict(X_test)
acc = accuracy_score(y_test, y_pred)

print(f"\nAccuracy: {acc * 100:.2f}%\n")
print(classification_report(y_test, y_pred, target_names=["Safe", "Phishing"]))

cm = confusion_matrix(y_test, y_pred)
plt.figure(figsize=(6, 4))
sns.heatmap(cm, annot=True, fmt="d", cmap="Blues",
            xticklabels=["Safe", "Phishing"],
            yticklabels=["Safe", "Phishing"])
plt.title(f"Confusion Matrix  (Accuracy: {acc*100:.1f}%)")
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.tight_layout()
plt.savefig("confusion_matrix.png", dpi=150)
plt.show()
print("Confusion matrix saved to confusion_matrix.png")

# ── Live prediction demo ──────────────────────────────────────────────────────

def predict(email: str) -> str:
    tfidf_feat = tfidf.transform([email])
    manual_feat = extract_manual_features([email])
    combined = hstack([tfidf_feat, manual_feat])
    label = clf.predict(combined)[0]
    prob = clf.predict_proba(combined)[0][label]
    return f"{'🚨 Phishing' if label == 1 else '✅ Safe'}  (confidence: {prob*100:.1f}%)"

test_emails = [
    "Click here to claim your free prize at http://win-now.scam.net/claim",
    "Hi, your team meeting is at 3pm tomorrow. See the attached agenda.",
    "URGENT: Your account will be suspended! Verify at http://secure.fakebank.xyz",
    "Your order has been shipped and will arrive by Friday.",
]

print("\n── Live Predictions ──────────────────────────────────────────────")
for email in test_emails:
    print(f"\n  Email : {email[:80]}...")
    print(f"  Result: {predict(email)}")
