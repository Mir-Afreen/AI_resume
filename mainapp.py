from similarity import calculate_similarity

jd = "python machine learning sql pandas numpy"

candidates = {
    "resume1.pdf": {
        "cleaned_text": "python sql pandas numpy machine learning"
    },
    "resume2.pdf": {
        "cleaned_text": "java react javascript frontend development"
    }
}

scores = calculate_similarity(jd, candidates)

print(scores)