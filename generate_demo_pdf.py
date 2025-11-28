#!/usr/bin/env python
"""
Generate a demo PDF with AcroForm fields for testing
"""
from pypdf import PdfWriter
from pypdf.generic import NameObject, TextStringObject, ArrayObject, DictionaryObject, NumberObject

def create_demo_pdf():
    """Create a simple PDF with form fields"""
    writer = PdfWriter()
    
    # Add a blank page
    from pypdf.generic import RectangleObject
    from pypdf import PageObject
    
    # Create a blank page (A4 size: 595 x 842 points)
    page = PageObject.create_blank_page(width=595, height=842)
    
    # Add the page
    writer.add_page(page)
    
    # Create form fields
    writer.add_form_field(
        field={
            '/FT': NameObject('/Tx'),  # Text field
            '/T': TextStringObject('nom'),
            '/V': TextStringObject(''),
            '/Rect': ArrayObject([NumberObject(50), NumberObject(700), NumberObject(300), NumberObject(720)]),
        }
    )
    
    writer.add_form_field(
        field={
            '/FT': NameObject('/Tx'),
            '/T': TextStringObject('prenom'),
            '/V': TextStringObject(''),
            '/Rect': ArrayObject([NumberObject(50), NumberObject(660), NumberObject(300), NumberObject(680)]),
        }
    )
    
    writer.add_form_field(
        field={
            '/FT': NameObject('/Tx'),
            '/T': TextStringObject('email'),
            '/V': TextStringObject(''),
            '/Rect': ArrayObject([NumberObject(50), NumberObject(620), NumberObject(300), NumberObject(640)]),
        }
    )
    
    writer.add_form_field(
        field={
            '/FT': NameObject('/Tx'),
            '/T': TextStringObject('telephone'),
            '/V': TextStringObject(''),
            '/Rect': ArrayObject([NumberObject(50), NumberObject(580), NumberObject(300), NumberObject(600)]),
        }
    )
    
    writer.add_form_field(
        field={
            '/FT': NameObject('/Btn'),  # Button field (checkbox)
            '/T': TextStringObject('accepte_conditions'),
            '/V': NameObject('/Off'),
            '/Rect': ArrayObject([NumberObject(50), NumberObject(540), NumberObject(70), NumberObject(560)]),
        }
    )
    
    # Save the PDF
    with open('demo_form.pdf', 'wb') as output_file:
        writer.write(output_file)
    
    print("✓ demo_form.pdf créé avec succès !")
    print("  Champs créés : nom, prenom, email, telephone, accepte_conditions")

if __name__ == '__main__':
    create_demo_pdf()

