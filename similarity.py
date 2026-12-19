
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def calculate_similarity(jd_text, candidate_results):

    # Step 1: Prepare all documents
    documents = [jd_text]

    for result in candidate_results.values():
        documents.append(result["cleaned_text"])

    # Step 2: Convert text into TF-IDF vectors
    vectorizer = TfidfVectorizer()

    tfidf_matrix = vectorizer.fit_transform(documents)

    # Step 3: Compare JD with every resume
    scores = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:]
    )[0]

    # Step 4: Store candidate scores
    results = {}

    filenames = list(candidate_results.keys())

    for filename, score in zip(filenames, scores):
        results[filename] = round(score * 100, 2)

    return results
