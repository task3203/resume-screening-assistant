from app.services.resume_parser_service import ResumeParserService
from app.services.resume_information_extractor import ResumeInformationExtractor

text = ResumeParserService.parse(
    "../data/resumes/sample_resume.pdf"
)

resume = ResumeInformationExtractor.extract(text)

print(resume)