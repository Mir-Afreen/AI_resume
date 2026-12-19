from text_preprocessing import preprocess_text
from skill_extrator import extract_skill, SKILLS


def process_job_description(jd_text):

    # Step 1: Preprocess the job description
    cleaned_tokens = preprocess_text(jd_text)

    # Convert list of words into a string
    cleaned_text = " ".join(cleaned_tokens)

    # Step 2: Extract technical skills
    extracted_skills = extract_skill(
        jd_text.lower(),
        SKILLS
    )

    # Step 3: Return processed information
    return {
        "cleaned_text": cleaned_text,
        "skills": extracted_skills
    }
