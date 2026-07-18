from pathlib import Path

from app.parsers.pdf_parser import PDFParser
from app.parsers.docx_parser import DOCXParser
from app.parsers.text_cleaner import TextCleaner


class ResumeParserService:

    @staticmethod
    def parse(file_path: str):

        extension = Path(file_path).suffix.lower()

        if extension == ".pdf":
            text = PDFParser.extract_text(file_path)

        elif extension == ".docx":
            text = DOCXParser.extract_text(file_path)

        else:
            raise ValueError("Unsupported file format")

        return TextCleaner.clean(text)