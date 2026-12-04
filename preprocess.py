import pandas as pd
import re
import os
path = "data/fake_job_postings.csv"
if not os.path.exists(path):
    path = "data/fake_job_postings.zip"
df = pd.read_csv(path)
df = pd.read_csv("data/fake_job_postings.csv")

# Text columns-a onna serkkanum
text_cols = ["title", "company_profile", "description", "requirements", "benefits"]
df[text_cols] = df[text_cols].fillna("")
df["text"] = df[text_cols].agg(" ".join, axis=1)

def clean(t):
    t = t.lower()
    t = re.sub(r"<.*?>", " ", t)          # HTML remove
    t = re.sub(r"http\S+", " url ", t)    # links
    t = re.sub(r"[^a-z\s]", " ", t)       # symbols, numbers
    t = re.sub(r"\s+", " ", t).strip()
    return t

df["clean_text"] = df["text"].apply(clean)

df[["clean_text", "fraudulent"]].to_csv("data/clean_jobs.csv", index=False)
print("Done:", df.shape)
print(df["clean_text"].iloc[0][:300])
