@echo off
REM LexiChain Run Script
REM Usage: run.bat <script_name> [args]
REM Example: run.bat process_documents.py

set SCRIPT=%1
if "%SCRIPT%"=="" (
    echo [ERROR] No script specified.
    echo Usage: run.bat ^<script_name^>
    echo Example: run.bat process_documents.py
    pause
    exit /b 1
)

if not exist "venv" (
    echo [ERROR] Virtual environment 'venv' not found.
    echo Please run: python -m venv venv
    pause
    exit /b 1
)

echo [INFO] Running %SCRIPT% via LexiChain Environment...
".\venv\Scripts\python.exe" %*

if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Script failed with exit code %ERRORLEVEL%
    pause
)
