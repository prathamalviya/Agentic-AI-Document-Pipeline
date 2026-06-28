import os
import pandas as pd 
from pypdf import PdfReader
from docx import Document
from pptx import Presentation
from PIL import Image
import pytesseract

class ExtractionAgent:
    def extract_pdf(self,path):
        reader=PdfReader(path)
        text=""
        for page in reader.pages:
            page_text=page.extract_text()

            if page_text:
                text+=page_text
        return text

    def extract_docx(self,path):
        doc=Document(path)
        return "\n".join(
            [p.text for p in doc.paragraphs]
        )

    def extract_txt(self,path):
        with open(path,"r",encoding="utf-8") as f:
            return f.read()

    def extract_csv(self,path):
        df=pd.read_csv(path)
        return df.to_string()

    def extract_excel(self,path):
        df=pd.read_excel(path)
        return df.to_string()

    def extarct_ppt(self,path):
        prs=presentation(path)
        text=""
        for slide in prs.slides:
            for shape in slide.shapes:
                if hasattr(shape,"text"):
                    text+=shape.text+"\n"
        return text

    def extract_image(self,path):
        image=Image.open(path)
        return pytessseract.iamge_to_string(
            image
        )

    def extract_scanned_pdf(self,path):
        from pdf2image import convert_from_path
        pages=convert_from_path(path)
        text=""
        for page in pages:
            text+=pyteserract.image_to_string(
                page
            )
        return text

    def extract_text(self,path):
        extention=os.path.splitext(path)[1].lower()

        if extention==".pdf":
            return self.extract_pdf(path)
        
        elif extension==".docx":
            return self.extract_docx(path)
        
        elif extension==".txt":
            return self.extract_txt(path)
        
        elif extension==".csv":
            return self.extract_csv(path)
    
        elif extension in [".xlsx", ".xls"]:
            return self.extract_excel(path)
     
        elif extension in [".pptx", ".ppt"]:
            return self.extract_ppt(path)

        elif extension in [".jpg", ".jpeg", ".png"]:
            return self.extension_extract_image(path)
        
        else:
            return "Unsupported file type"