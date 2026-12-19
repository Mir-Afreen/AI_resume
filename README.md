# TalentMatch AI – Intelligent Resume Screening System

**TalentMatch AI** is an AI-powered resume screening system designed to help recruiters efficiently evaluate and rank multiple candidate resumes against a specific job
description. The main objective is to reduce manual resume screening efforts by automating document processing, skill extraction, and candidate matching.

# How I Built It

I developed the application using **Python and Streamlit**, following a modular architecture that separates document extraction, text preprocessing, skill extraction
, similarity calculation, and candidate ranking.The process begins when a recruiter provides a job description by either pasting text or uploading a PDF/DOCX document.
The recruiter can then upload multiple candidate resumes in PDF format.For document processing, I implemented PDF text extraction using **pdfplumber** and DOCX extraction
using **python-docx**. The extracted text is passed through an NLP preprocessing pipeline built with **NLTK**, which performs lowercasing, tokenization, stop-word removal,
part-of-speech tagging, and lemmatization. Next, I developed a skill extraction module that identifies relevant technical skills from job descriptions and candidate resumes 
using a predefined skill dictionary.

# System Architecture
The application follows a modular processing pipeline:

1. **Input Layer:** Accepts job descriptions and multiple candidate resumes.
2. **Document Extraction Layer:** Extracts textual content from PDF and DOCX files.
3. **NLP Preprocessing Layer:** Cleans and normalizes extracted text using NLTK.
4. **Skill Extraction Layer:** Identifies technical skills using predefined keywords.
5. **Similarity Engine:** Uses TF-IDF vectorization and cosine similarity to measure textual similarity between the job description and each resume.
6. **Ranking Engine:** Sorts candidates based on their calculated similarity scores.
7. **Presentation Layer:** Displays candidate rankings, match percentages, extracted skills, and screening summaries through a Streamlit dashboard.

### Technologies Used

Python, Streamlit, NLTK, Scikit-learn, TF-IDF, Cosine Similarity, pdfplumber, and python-docx.

### Outcome

TalentMatch AI demonstrates how NLP and machine learning techniques can automate an important recruitment workflow, helping recruiters organize candidate 
information and prioritize resumes for further evaluation. It is designed as a decision-support tool rather than a replacement for human hiring decisions.
