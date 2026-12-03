import re
import joblib
import numpy as np
from security import check_text, check_email, check_url

model = joblib.load("models/model.pkl")
tfidf = joblib.load("models/tfidf.pkl")
feature_names = np.array(tfidf.get_feature_names_out())

def clean(t):
    t = t.lower()
    t = re.sub(r"<.*?>", " ", t)
    t = re.sub(r"http\S+", " url ", t)
    t = re.sub(r"[^a-z\s]", " ", t)
    return re.sub(r"\s+", " ", t).strip()

def top_words(text, n=5):
    vec = tfidf.transform([clean(text)])
    contrib = vec.toarray()[0] * model.coef_[0]
    idx = np.argsort(contrib)[::-1][:n]
    return [feature_names[i] for i in idx if contrib[i] > 0]

def analyze(text, email="", url=""):
    ml_prob = model.predict_proba(tfidf.transform([clean(text)]))[0][1]
    phrases = check_text(text)
    reasons = []
    score = ml_prob * 60

    if phrases:
        score += min(len(phrases) * 10, 25)
        reasons.append("Scam phrases: " + ", ".join(phrases))
    if email and check_email(email):
        score += 10
        reasons.append("HR uses free email domain")
    if url:
        flags = check_url(url)
        if flags:
            score += min(len(flags) * 5, 15)
            reasons.append("URL issues: " + ", ".join(flags))

    score = min(round(score), 100)
    label = "FAKE" if score >= 50 else "SUSPICIOUS" if score >= 30 else "LIKELY REAL"

    words = top_words(text)
    if words:
        reasons.append("Words that raised ML suspicion: " + ", ".join(words))

    return {"risk": score, "label": label, "ml_prob": round(ml_prob * 100), "reasons": reasons}

if __name__ == "__main__":
    r = analyze(
        "Urgent joining! Pay registration fee Rs 2000. No interview. Earn 5000 per day from home.",
        email="hr.jobs@gmail.com",
        url="http://careers-hiring.xyz/apply",
    )
    print(r)