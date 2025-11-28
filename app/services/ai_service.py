import os
import logging
from openai import OpenAI

logger = logging.getLogger(__name__)

class AIService:
    """Service for AI-powered field suggestions (optional)"""
    
    @staticmethod
    def is_enabled():
        """Check if AI service is enabled"""
        api_key = os.environ.get('OPENAI_API_KEY', '')
        return bool(api_key)
    
    @staticmethod
    def suggest_field_properties(field_name, field_type, context_text=''):
        """
        Suggest label, validation rules for a field using AI
        Returns: dict with suggested properties
        """
        if not AIService.is_enabled():
            return None
        
        try:
            client = OpenAI(api_key=os.environ.get('OPENAI_API_KEY'))
            
            prompt = f"""Tu es un assistant qui aide à créer des formulaires web à partir de champs PDF.

Champ PDF: "{field_name}"
Type actuel: {field_type}
Contexte: {context_text if context_text else "Aucun"}

Suggère:
1. Un label en français clair et professionnel pour ce champ
2. Si le champ devrait être requis (oui/non)
3. Des règles de validation appropriées

Réponds en JSON avec cette structure:
{{
    "label": "Label suggéré",
    "required": true/false,
    "validation_hint": "Description courte de la validation recommandée"
}}
"""
            
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "Tu es un assistant expert en formulaires."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=200
            )
            
            import json
            suggestion = json.loads(response.choices[0].message.content)
            logger.info(f"AI suggestion for {field_name}: {suggestion}")
            return suggestion
        
        except Exception as e:
            logger.error(f"Error getting AI suggestion: {str(e)}")
            return None

