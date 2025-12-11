@echo off
echo Checking Git installation...
git --version
if errorlevel 1 (
    echo ERROR: Git is not installed or not in PATH
    echo Please install Git from: https://git-scm.com/download/win
    pause
    exit /b 1
)

echo.
echo Initializing Git repository...
git init

echo.
echo Adding remote repository...
git remote remove origin 2>nul
git remote add origin https://github.com/Ambai-dev/my-tested-project.git

echo.
echo Adding all files...
git add .

echo.
echo Creating commit...
git commit -m "Initial commit: Add project files"

echo.
echo Setting branch to main...
git branch -M main

echo.
echo Pushing to GitHub...
echo You may be prompted for credentials...
git push -u origin main

echo.
echo Done!
pause

