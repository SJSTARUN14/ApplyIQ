import spacy
from collections import Counter

# Load NLP model
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    import subprocess
    import sys
    print("Downloading en_core_web_sm model...")
    subprocess.check_call([sys.executable, "-m", "spacy", "download", "en_core_web_sm"])
    nlp = spacy.load("en_core_web_sm")

def extract_keywords(text):
    """Extract nouns and proper nouns from the text to serve as keywords/skills."""
    doc = nlp(text.lower())
    # Filter out stop words and punctuation
    keywords = [token.lemma_ for token in doc if not token.is_stop and not token.is_punct and token.pos_ in ['NOUN', 'PROPN']]
    return keywords

def calculate_ats_score(resume_text, jd_text):
    """
    Calculate an ATS match score based on keyword overlap between 
    the Resume and the Job Description (JD).
    """
    resume_keywords = extract_keywords(resume_text)
    jd_keywords = extract_keywords(jd_text)
    
    # Calculate word frequency for JD
    jd_freq = Counter(jd_keywords)
    
    # Calculate matches
    match_count = 0
    total_required = len(jd_freq)
    
    if total_required == 0:
        return 0.0
        
    for kw in set(resume_keywords):
        if kw in jd_freq:
            match_count += 1
            
    score = min(100.0, (match_count / total_required) * 100)
    return round(score, 2)

if __name__ == "__main__":
    # Sample Test Data
    sample_jd = """
    We are looking for a Software Engineer with experience in Java, Spring Boot, and Python.
    The ideal candidate should have knowledge of REST APIs, PostgreSQL, and Docker. 
    Experience with NLP libraries like spaCy and building CI/CD pipelines using GitHub Actions is a plus.
    """
    
    sample_resume = """
    Software Engineer with experience in Java, Spring Boot, and Python.
    I have deep knowledge of REST APIs, PostgreSQL, and Docker.
    I have hands-on experience with NLP libraries like spaCy and building CI/CD pipelines using GitHub Actions.
    """
    
    print("--- 🔍 ApplyIQ ATS Scoring Engine (spaCy) ---")
    print(f"JD Keywords: {', '.join(set(extract_keywords(sample_jd)))}")
    print(f"Resume Keywords: {', '.join(set(extract_keywords(sample_resume)))}")
    print("-" * 50)
    
    score = calculate_ats_score(sample_resume, sample_jd)
    print(f"ATS Match Score: {score}%")
    
    if score >= 90:
        print("Status: EXCELLENT MATCH! 🚀 (>90+ threshold met for ApplyIQ)")
    elif score >= 75:
        print("Status: STRONG MATCH ✅")
    else:
        print("Status: NEEDS IMPROVEMENT ❌")
