import csv
import json
from io import StringIO
from datetime import datetime

class ExportService:
    """Service for exporting submissions"""
    
    @staticmethod
    def export_to_json(submissions):
        """Export submissions to JSON"""
        data = []
        for submission in submissions:
            data.append({
                'id': submission.id,
                'created_at': submission.created_at.isoformat(),
                'data': submission.get_data()
            })
        return json.dumps(data, ensure_ascii=False, indent=2)
    
    @staticmethod
    def export_to_csv(submissions, fields):
        """Export submissions to CSV"""
        output = StringIO()
        
        if not submissions:
            return ''
        
        # Create headers
        headers = ['ID', 'Date de soumission']
        field_names = []
        for field in fields:
            headers.append(field.label)
            field_names.append(field.pdf_name)
        
        writer = csv.writer(output)
        writer.writerow(headers)
        
        # Write data rows
        for submission in submissions:
            data = submission.get_data()
            row = [
                submission.id,
                submission.created_at.strftime('%Y-%m-%d %H:%M:%S')
            ]
            
            for field_name in field_names:
                value = data.get(field_name, '')
                # Handle lists (checkboxes)
                if isinstance(value, list):
                    value = ', '.join(value)
                row.append(value)
            
            writer.writerow(row)
        
        return output.getvalue()

