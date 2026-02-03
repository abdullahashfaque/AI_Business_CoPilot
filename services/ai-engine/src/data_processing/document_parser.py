import io
import pandas as pd
from pypdf import PdfReader
from docx import Document
from pptx import Presentation
from typing import Dict, Any, Optional
from fastapi import UploadFile

class DocumentParser:
    """Handles parsing of various document formats using free libraries."""
    
    @staticmethod
    async def parse_file(file: UploadFile) -> Dict[str, Any]:
        """
        Detects file type and routes to appropriate parser.
        Returns extracted text and metadata.
        """
        content = await file.read()
        filename = file.filename.lower()
        file_obj = io.BytesIO(content)
        
        try:
            if filename.endswith('.csv'):
                return DocumentParser._parse_csv(file_obj)
            elif filename.endswith('.pdf'):
                return DocumentParser._parse_pdf(file_obj)
            elif filename.endswith('.docx'):
                return DocumentParser._parse_docx(file_obj)
            elif filename.endswith('.pptx'):
                return DocumentParser._parse_pptx(file_obj)
            elif filename.endswith(('.xls', '.xlsx')):
                return DocumentParser._parse_excel(file_obj)
            else:
                return {
                    "text": content.decode('utf-8', errors='ignore'),
                    "metadata": {"type": "text/plain", "pages": 1}
                }
        except Exception as e:
            return {"error": str(e), "text": ""}

    @staticmethod
    def _parse_csv(file_obj) -> Dict[str, Any]:
        try:
            df = pd.read_csv(file_obj)
        except UnicodeDecodeError:
            file_obj.seek(0)
            try:
                df = pd.read_csv(file_obj, encoding='latin-1')
            except UnicodeDecodeError:
                file_obj.seek(0)
                df = pd.read_csv(file_obj, encoding='cp1252')
        
        # Replace NaN with None (which becomes null in JSON)
        df = df.where(pd.notnull(df), None)
                
        return {
            "text": df.to_string(),
            "metadata": {
                "type": "csv",
                "rows": len(df),
                "columns": list(df.columns)
            },
            "raw_data": df.to_dict(orient='records')
        }

    @staticmethod
    def _parse_excel(file_obj) -> Dict[str, Any]:
        df = pd.read_excel(file_obj)
        
        # Replace NaN with None
        df = df.where(pd.notnull(df), None)
        
        return {
            "text": df.to_string(),
            "metadata": {
                "type": "excel",
                "rows": len(df),
                "columns": list(df.columns)
            },
            "raw_data": df.to_dict(orient='records')
        }

    @staticmethod
    def _parse_pdf(file_obj) -> Dict[str, Any]:
        reader = PdfReader(file_obj)
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"
        return {
            "text": text,
            "metadata": {"type": "pdf", "pages": len(reader.pages)}
        }

    @staticmethod
    def _parse_docx(file_obj) -> Dict[str, Any]:
        doc = Document(file_obj)
        text = "\n".join([para.text for para in doc.paragraphs])
        return {
            "text": text,
            "metadata": {"type": "docx", "paragraphs": len(doc.paragraphs)}
        }

    @staticmethod
    def _parse_pptx(file_obj) -> Dict[str, Any]:
        prs = Presentation(file_obj)
        text = []
        for slide in prs.slides:
            for shape in slide.shapes:
                if hasattr(shape, "text"):
                    text.append(shape.text)
        return {
            "text": "\n".join(text),
            "metadata": {"type": "pptx", "slides": len(prs.slides)}
        }
