# certificate_utils.py

from io import BytesIO
from django.core.files.base import ContentFile
from PyPDF2 import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import os

def generate_certificate_pdf(student, course, template_path):
    """
    Generates a certificate PDF in memory using PyPDF2 and ReportLab.
    Returns a Django ContentFile.
    """
    input_pdf = template_path  # absolute path to template file
    pdf_reader = PdfReader(input_pdf)
    pdf_writer = PdfWriter()

    # First page modification
    page = pdf_reader.pages[0]

    # Create overlay with student's name
    packet = BytesIO()
    c = canvas.Canvas(packet)

    # Load custom font
    font_path = "static/font/PinyonScript-Regular.ttf"  # make sure this is correct or use an absolute path
    if not os.path.isfile(font_path):
        raise FileNotFoundError("Font file not found at path: " + font_path)

    pdfmetrics.registerFont(TTFont("PinyonScript-Regular", font_path))
    c.setFont("PinyonScript-Regular", 45)
    c.setFillColorRGB(1.0, 0.84, 0.0)  # Gold color
    c.drawString(280, 268, student.name)  # Customize X/Y if needed
    c.save()

    packet.seek(0)
    overlay_reader = PdfReader(packet)
    overlay_page = overlay_reader.pages[0]
    page.merge_page(overlay_page)
    pdf_writer.add_page(page)

    # Add remaining pages if any
    for p in pdf_reader.pages[1:]:
        pdf_writer.add_page(p)

    # Save to in-memory buffer
    output_buffer = BytesIO()
    pdf_writer.write(output_buffer)
    output_buffer.seek(0)
    # print("calleeded fuck ")
    filename = f"{student.student_id}_{course.course_id}.pdf"
    return ContentFile(output_buffer.read(), name=filename)
