import os
import logging
from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject, BooleanObject

logger = logging.getLogger(__name__)

class PDFService:
    """Service for PDF parsing and filling"""
    
    @staticmethod
    def parse_pdf(pdf_path):
        """
        Parse PDF and extract form fields
        Returns: dict with page_count and list of fields
        """
        try:
            reader = PdfReader(pdf_path)
            page_count = len(reader.pages)
            
            # Get form fields
            fields_dict = reader.get_fields()
            
            if not fields_dict:
                raise ValueError("Aucun champ AcroForm détecté dans ce PDF")
            
            fields = []
            for field_name, field_data in fields_dict.items():
                field_info = {
                    'pdf_name': field_name,
                    'field_type': PDFService._detect_field_type(field_data),
                    'label': field_name,  # Default label is the PDF field name
                    'page': PDFService._get_field_page(reader, field_name),
                    'options': PDFService._get_field_options(field_data)
                }
                fields.append(field_info)
            
            return {
                'page_count': page_count,
                'fields': fields
            }
        
        except Exception as e:
            logger.error(f"Error parsing PDF {pdf_path}: {str(e)}")
            raise
    
    @staticmethod
    def _detect_field_type(field_data):
        """Detect field type from PDF field data"""
        field_type = field_data.get('/FT', '')
        field_flags = field_data.get('/Ff', 0)
        
        if field_type == '/Btn':
            # Button field - could be checkbox or radio
            if field_flags & (1 << 15):  # Radio flag
                return 'radio'
            else:
                return 'checkbox'
        elif field_type == '/Ch':
            # Choice field - select/dropdown
            return 'select'
        elif field_type == '/Tx':
            # Text field - default to text, admin can change to email/number/date
            return 'text'
        else:
            return 'text'
    
    @staticmethod
    def _get_field_page(reader, field_name):
        """Try to determine which page a field is on (approximate)"""
        # This is a simplified approach - returns 1 by default
        # In practice, we'd need to check annotations on each page
        return 1
    
    @staticmethod
    def _get_field_options(field_data):
        """Extract options for select/radio fields"""
        options = []
        if '/Opt' in field_data:
            opt_data = field_data['/Opt']
            if isinstance(opt_data, list):
                for item in opt_data:
                    if isinstance(item, str):
                        options.append(item)
                    elif hasattr(item, 'get_object'):
                        obj = item.get_object()
                        if isinstance(obj, str):
                            options.append(obj)
        return options
    
    @staticmethod
    def fill_pdf(source_pdf_path, output_pdf_path, field_data):
        """
        Fill PDF form fields with provided data
        field_data: dict mapping pdf_field_name -> value
        """
        try:
            reader = PdfReader(source_pdf_path)
            writer = PdfWriter()
            
            # Copy all pages
            for page in reader.pages:
                writer.add_page(page)
            
            # Update form fields
            if writer.get_fields():
                writer.update_page_form_field_values(
                    writer.pages[0],  # Note: this updates all pages in pypdf
                    field_data,
                    auto_regenerate=False
                )
                
                # Set need appearances flag
                if '/AcroForm' in writer._root_object:
                    writer._root_object['/AcroForm'].update({
                        NameObject('/NeedAppearances'): BooleanObject(True)
                    })
            
            # Write output
            with open(output_pdf_path, 'wb') as output_file:
                writer.write(output_file)
            
            logger.info(f"Successfully filled PDF: {output_pdf_path}")
            return True
        
        except Exception as e:
            logger.error(f"Error filling PDF: {str(e)}")
            raise
    
    @staticmethod
    def flatten_pdf(pdf_path, output_path):
        """
        Flatten PDF form fields (optional - not used in v1)
        """
        # Not implemented in v1 - fields remain editable
        pass

