import pytest
import os
from pypdf import PdfWriter
from pypdf.generic import NameObject, TextStringObject, ArrayObject, NumberObject
from app.services.pdf_service import PDFService

@pytest.fixture
def sample_pdf(tmp_path):
    """Create a sample PDF with form fields"""
    pdf_path = tmp_path / "test_form.pdf"
    
    writer = PdfWriter()
    
    # Create a blank page
    from pypdf import PageObject
    page = PageObject.create_blank_page(width=595, height=842)
    writer.add_page(page)
    
    # Add form fields
    writer.add_form_field(
        field={
            '/FT': NameObject('/Tx'),
            '/T': TextStringObject('name'),
            '/V': TextStringObject(''),
            '/Rect': ArrayObject([NumberObject(50), NumberObject(700), NumberObject(300), NumberObject(720)]),
        }
    )
    
    writer.add_form_field(
        field={
            '/FT': NameObject('/Tx'),
            '/T': TextStringObject('email'),
            '/V': TextStringObject(''),
            '/Rect': ArrayObject([NumberObject(50), NumberObject(660), NumberObject(300), NumberObject(680)]),
        }
    )
    
    with open(pdf_path, 'wb') as f:
        writer.write(f)
    
    return str(pdf_path)

def test_parse_pdf(sample_pdf):
    """Test PDF parsing"""
    result = PDFService.parse_pdf(sample_pdf)
    
    assert 'page_count' in result
    assert 'fields' in result
    assert result['page_count'] == 1
    assert len(result['fields']) == 2
    
    # Check field properties
    field_names = [f['pdf_name'] for f in result['fields']]
    assert 'name' in field_names
    assert 'email' in field_names

def test_fill_pdf(sample_pdf, tmp_path):
    """Test PDF filling"""
    output_path = tmp_path / "filled.pdf"
    
    field_data = {
        'name': 'John Doe',
        'email': 'john@example.com'
    }
    
    result = PDFService.fill_pdf(sample_pdf, str(output_path), field_data)
    
    assert result == True
    assert os.path.exists(output_path)
    
    # Verify the filled PDF has correct data
    from pypdf import PdfReader
    reader = PdfReader(str(output_path))
    fields = reader.get_fields()
    
    assert fields['name'].get('/V') == 'John Doe'
    assert fields['email'].get('/V') == 'john@example.com'

def test_detect_field_type():
    """Test field type detection"""
    # Text field
    text_field = {'/FT': '/Tx'}
    assert PDFService._detect_field_type(text_field) == 'text'
    
    # Checkbox
    checkbox_field = {'/FT': '/Btn', '/Ff': 0}
    assert PDFService._detect_field_type(checkbox_field) == 'checkbox'
    
    # Choice/Select
    select_field = {'/FT': '/Ch'}
    assert PDFService._detect_field_type(select_field) == 'select'

