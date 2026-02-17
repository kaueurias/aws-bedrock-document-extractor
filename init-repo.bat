@echo off
echo ========================================
echo AWS Bedrock Document Extractor
echo GitHub Repository Initialization
echo ========================================
echo.

REM Check if git is installed
git --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Git is not installed!
    echo Please install Git from: https://git-scm.com/
    pause
    exit /b 1
)

echo [1/6] Initializing Git repository...
git init
if errorlevel 1 (
    echo ERROR: Failed to initialize Git repository
    pause
    exit /b 1
)

echo [2/6] Adding all files...
git add .
if errorlevel 1 (
    echo ERROR: Failed to add files
    pause
    exit /b 1
)

echo [3/6] Creating initial commit...
git commit -m "Initial commit: AWS Bedrock Document Extractor"
if errorlevel 1 (
    echo ERROR: Failed to create commit
    pause
    exit /b 1
)

echo [4/6] Renaming branch to main...
git branch -M main
if errorlevel 1 (
    echo ERROR: Failed to rename branch
    pause
    exit /b 1
)

echo.
echo ========================================
echo Repository initialized successfully!
echo ========================================
echo.
echo Next steps:
echo.
echo 1. Create a new repository on GitHub:
echo    https://github.com/new
echo.
echo 2. Repository name: aws-bedrock-document-extractor
echo    Description: Serverless document data extraction using AWS Bedrock Claude Opus 4.6
echo    Visibility: Public
echo.
echo 3. Run these commands (replace YOUR_USERNAME):
echo.
echo    git remote add origin https://github.com/YOUR_USERNAME/aws-bedrock-document-extractor.git
echo    git push -u origin main
echo.
echo Or use GitHub CLI:
echo    gh repo create aws-bedrock-document-extractor --public --source=. --push
echo.
echo See GITHUB_SETUP.md for detailed instructions.
echo.
pause
