# AI Career Advisor 🚀

An AI-powered Career Advisor that analyzes a user's resume and skills to recommend:

- Jobs
- Internships
- Learning Paths
- Certifications
- Career Guidance

The application uses Machine Learning, NLP, RAG (Retrieval-Augmented Generation), FAISS, Hugging Face Embeddings, and Streamlit.

---

## Features

✅ Resume Upload (PDF/DOCX)

✅ Resume Skill Extraction

✅ Job Recommendation

✅ Internship Recommendation

✅ Certification Recommendation

✅ Learning Path Suggestion

✅ Semantic Search using FAISS

✅ RAG-based Career Guidance

✅ Interactive Streamlit Dashboard

---

## Tech Stack

### Frontend
- Streamlit

### Backend
- Python

### Machine Learning
- Scikit-Learn
- TF-IDF Vectorization
- Cosine Similarity

### NLP
- Sentence Transformers
- Hugging Face Embeddings

### RAG
- LangChain
- FAISS

### Resume Processing
- PyPDF
- Docx2txt

---

## Project Structure

AI_Career_Advisor/

├── app.py

├── resume_parser.py

├── career_recommender.py

├── rag_engine.py

├── jobs_dataset.csv

├── requirements.txt

├── .env

└── README.md

---

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/AI_Career_Advisor.git

cd AI_Career_Advisor
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Required Libraries

```bash
pip install streamlit
pip install pandas
pip install numpy
pip install scikit-learn
pip install langchain
pip install langchain-community
pip install langchain-openai
pip install faiss-cpu
pip install sentence-transformers
pip install pypdf
pip install docx2txt
pip install python-dotenv
pip install openai
pip install tiktoken
```

---

## Run Application

```bash
streamlit run app.py
```

---

## How It Works


Upload Resume

Supported Formats:

- PDF
- DOCX


Resume text is extracted.


TF-IDF and Cosine Similarity are used to match skills.


Best career options are recommended.


FAISS Vector Database stores embeddings.


RAG retrieves relevant information for career guidance.

---

Input Skills:

- Python
- Machine Learning
- Data Analysis

Output:

Job Role:
- AI Engineer

Internship:
- Machine Learning Intern

Certification:
- TensorFlow Developer Certificate

Learning Path:
- Python
- Machine Learning
- Deep Learning
- MLOps

---


- Machine Learning
- NLP
- RAG
- Semantic Search
- Embeddings
- Vector Databases
- TF-IDF
- Cosine Similarity

--

- GPT Integration
- LinkedIn Profile Analysis
- ATS Resume Scoring
- Job Scraping APIs
- Personalized Roadmaps
- Interview Question Generator

---



BS Information Technology

AI / ML Enthusiast