import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer

from sklearn.metrics.pairwise import cosine_similarity


def recommend_career(resume_text):

    jobs = pd.read_csv("jobs_dataset.csv")

    vectorizer = TfidfVectorizer()

    vectors = vectorizer.fit_transform(
        jobs["Skills"].tolist() + [resume_text]
    )

    similarity = cosine_similarity(
        vectors[-1],
        vectors[:-1]
    )

    best_match = similarity.argmax()

    job = jobs.iloc[best_match]

    return {
        "job": job["Job Title"],
        "skills": job["Skills"],
        "certification": job["Certification"]
    }