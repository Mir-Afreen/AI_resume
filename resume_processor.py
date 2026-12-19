from text_preprocessing import preprocess_text
from skill_extrator import extract_skill, SKILLS

def process_resume(resume_text):

    # Step 1: Preprocess resume text
    cleaned_tokens = preprocess_text(resume_text)

    cleaned_text = " ".join(cleaned_tokens)

    # Step 2: Extract technical skills
    extracted_skills = extract_skill(
        resume_text.lower(),
        SKILLS
    )

    # Step 3: Return processed information
    return {
        "cleaned_text": cleaned_text,
        "skills": extracted_skills
    }
