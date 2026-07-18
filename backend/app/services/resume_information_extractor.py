import re
from app.models.resume_model import Resume
SKILLS = [

    "python",
    "sql",
    "java",
    "docker",
    "aws",
    "azure",
    "gcp",
    "machine learning",
    "deep learning",
    "tensorflow",
    "pytorch",
    "langchain",
    "llamaindex",
    "fastapi",
    "flask",
    "git",
    "linux",
    "pandas",
    "numpy"
]
class ResumeInformationExtractor:

    @staticmethod
    def extract_email(text):

        pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"

        match = re.search(pattern, text)

        if match:
            return match.group()

        return ""
    
    @staticmethod
    def extract_phone(text):

        pattern = r"\+?\d[\d\s\-]{8,15}"

        match = re.search(pattern, text)

        if match:
            return match.group()

        return ""
    @staticmethod
    def extract_name(text):

        lines = text.split("\n")

        for line in lines:

            if line.strip():

                return line.strip()

        return ""
    @staticmethod
    def extract_skills(text):

        text = text.lower()

        skills = []

        for skill in SKILLS:

            if skill in text:
                skills.append(skill)

        return skills
    @staticmethod
    def extract(text):

        return Resume(
            name=ResumeInformationExtractor.extract_name(text),
            email=ResumeInformationExtractor.extract_email(text),
            phone=ResumeInformationExtractor.extract_phone(text),
            skills=ResumeInformationExtractor.extract_skills(text),
            experience="",
            education=""
        )
