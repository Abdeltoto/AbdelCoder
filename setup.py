#!/usr/bin/env python
"""
Setup script for FormPDF - Helps with initial configuration
"""
import os
import secrets
import sys

def create_env_file():
    """Create .env file with secure defaults"""
    if os.path.exists('.env'):
        response = input('.env file already exists. Overwrite? (y/N): ')
        if response.lower() != 'y':
            print('Skipping .env creation.')
            return
    
    print('\n🔧 Configuration de FormPDF\n')
    
    # Generate secure secret key
    secret_key = secrets.token_hex(32)
    print(f'✓ Clé secrète générée: {secret_key[:16]}...')
    
    # Get admin credentials
    admin_user = input('Nom d\'utilisateur admin [admin]: ').strip() or 'admin'
    
    while True:
        admin_pass = input('Mot de passe admin [admin123]: ').strip() or 'admin123'
        if len(admin_pass) >= 8:
            break
        print('⚠️  Le mot de passe doit contenir au moins 8 caractères.')
    
    # OpenAI API Key (optional)
    print('\n🤖 Configuration IA (optionnel)')
    print('Laissez vide si vous n\'avez pas de clé OpenAI ou ne souhaitez pas utiliser l\'IA.')
    openai_key = input('Clé API OpenAI [vide]: ').strip()
    
    # Create .env content
    env_content = f"""# Flask Configuration
SECRET_KEY={secret_key}
FLASK_ENV=development
FLASK_HOST=0.0.0.0
FLASK_PORT=5000

# Admin Credentials
ADMIN_USER={admin_user}
ADMIN_PASS={admin_pass}

# OpenAI API (optional)
OPENAI_API_KEY={openai_key}

# Upload Configuration
MAX_CONTENT_LENGTH=20971520
MAX_FIELDS=150

# Rate Limiting
RATELIMIT_ENABLED=true
"""
    
    # Write .env file
    with open('.env', 'w') as f:
        f.write(env_content)
    
    print('\n✓ Fichier .env créé avec succès !')
    print(f'  - Admin user: {admin_user}')
    print(f'  - Admin pass: {"*" * len(admin_pass)}')
    print(f'  - IA activée: {"Oui" if openai_key else "Non"}')

def create_directories():
    """Create necessary directories"""
    dirs = ['instance', 'uploads', 'outputs']
    created = []
    
    for dir_name in dirs:
        if not os.path.exists(dir_name):
            os.makedirs(dir_name)
            created.append(dir_name)
    
    if created:
        print(f'\n✓ Dossiers créés: {", ".join(created)}')
    else:
        print('\n✓ Tous les dossiers existent déjà')

def check_dependencies():
    """Check if dependencies are installed"""
    print('\n🔍 Vérification des dépendances...')
    
    try:
        import flask
        import flask_sqlalchemy
        import flask_login
        import pypdf
        print('✓ Toutes les dépendances sont installées')
        return True
    except ImportError as e:
        print(f'✗ Dépendances manquantes: {e}')
        print('\nInstallez-les avec:')
        print('  pip install -r requirements.txt')
        return False

def generate_demo_pdf():
    """Generate demo PDF"""
    response = input('\n📄 Générer un PDF de démonstration ? (Y/n): ')
    if response.lower() in ['', 'y', 'yes', 'o', 'oui']:
        try:
            import subprocess
            subprocess.run([sys.executable, 'generate_demo_pdf.py'], check=True)
            print('✓ PDF de démo généré: demo_form.pdf')
        except Exception as e:
            print(f'✗ Erreur lors de la génération du PDF: {e}')

def main():
    """Main setup function"""
    print('=' * 60)
    print(' FormPDF - Script de configuration')
    print('=' * 60)
    
    # Check dependencies first
    if not check_dependencies():
        print('\n⚠️  Installez d\'abord les dépendances avant de continuer.')
        sys.exit(1)
    
    # Create .env file
    create_env_file()
    
    # Create directories
    create_directories()
    
    # Optionally generate demo PDF
    generate_demo_pdf()
    
    print('\n' + '=' * 60)
    print('✅ Configuration terminée !')
    print('=' * 60)
    print('\nProchaines étapes:')
    print('  1. Vérifiez le fichier .env')
    print('  2. Lancez l\'application:')
    print('     python run.py')
    print('  3. Ouvrez http://localhost:5000/admin')
    print('\nConsultez QUICK_START.md pour plus d\'informations.')
    print('\n')

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print('\n\nConfiguration annulée.')
        sys.exit(0)
    except Exception as e:
        print(f'\n❌ Erreur: {e}')
        sys.exit(1)

