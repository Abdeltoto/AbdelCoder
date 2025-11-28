@echo off
REM FormPDF - Start script for Windows

REM Create necessary directories
if not exist "instance" mkdir instance
if not exist "uploads" mkdir uploads
if not exist "outputs" mkdir outputs

REM Set Flask environment variables
set FLASK_APP=run.py
set FLASK_ENV=development

REM Run the application
python run.py

