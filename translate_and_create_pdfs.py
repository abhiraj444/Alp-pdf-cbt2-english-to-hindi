import fitz
import sys
from deep_translator import GoogleTranslator
from reportlab.pdfgen import canvas
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
from reportlab.lib.pagesizes import letter
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
import time
import re
import os
import concurrent.futures

def preprocess_text(text):
    words = re.findall(r'\b[A-Za-z]{5,}\b', text)
    for word in set(words):
        text = re.sub(rf'\b({word})\b(?!\s*\()', rf'\1 (\1)', text)
    return text

def translate_chunk(chunk):
    translator = GoogleTranslator(source='en', target='hi')
    try:
        return translator.translate(chunk) + " "
    except Exception as e:
        print(f"Error in translation: {e}")
        return chunk + " "

def convert_pdf(input_path, output_path, max_pages=None):
    print(f"Processing {input_path} -> {output_path}")
    doc = fitz.open(input_path)

    pdfmetrics.registerFont(TTFont('Hindi', '/usr/share/fonts/truetype/noto/NotoSansDevanagari-Regular.ttf'))
    doc_template = SimpleDocTemplate(output_path, pagesize=letter)
    hindi_style = ParagraphStyle(name='HindiStyle', fontName='Hindi', fontSize=10, leading=14, wordWrap='CJK')

    story = []
    total_pages = len(doc)
    if max_pages is not None:
        total_pages = min(max_pages, total_pages)

    for page_num in range(total_pages):
        if page_num % 10 == 0:
            print(f"Page {page_num}/{total_pages}")
        page = doc[page_num]

        # Combine text of the page to reduce requests
        text = page.get_text("text").replace('\n', ' ').strip()
        if text:
            preprocessed_text = preprocess_text(text)
            chunks = [preprocessed_text[i:i+4500] for i in range(0, len(preprocessed_text), 4500)]

            with concurrent.futures.ThreadPoolExecutor(max_workers=5) as executor:
                results = list(executor.map(translate_chunk, chunks))
                translated = "".join(results)

            story.append(Paragraph(translated, hindi_style))
            story.append(Spacer(1, 10))

    print(f"Building PDF for {output_path}...")
    doc_template.build(story)
    print(f"Done building {output_path}.")

def main():
    files_to_process = [
        ("RRB ALP CBT Stage-II Fitter__PRACTICE SET 51 EXPR.pdf", "Hindi_Fitter.pdf"),
        ("RRB_ALP_STAGE_2_Part_A_&_B_ITI_Trade_Electrical_Group_So.pdf", "Hindi_Electrical.pdf")
    ]
    for input_file, output_file in files_to_process:
        convert_pdf(input_file, output_file)

if __name__ == "__main__":
    main()
