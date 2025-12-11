# Script to push files to GitHub repository
# Repository: https://github.com/Ambai-dev/my-tested-project.git

Write-Host "Checking if Git is installed..." -ForegroundColor Yellow

# Check if git is available
try {
    $gitVersion = git --version
    Write-Host "Git found: $gitVersion" -ForegroundColor Green
} catch {
    Write-Host "ERROR: Git is not installed or not in PATH" -ForegroundColor Red
    Write-Host "Please install Git from: https://git-scm.com/download/win" -ForegroundColor Yellow
    Write-Host "After installation, restart PowerShell and run this script again." -ForegroundColor Yellow
    exit 1
}

Write-Host "`nInitializing Git repository..." -ForegroundColor Yellow

# Initialize git repository if not already initialized
if (-not (Test-Path .git)) {
    git init
    Write-Host "Git repository initialized" -ForegroundColor Green
} else {
    Write-Host "Git repository already initialized" -ForegroundColor Green
}

Write-Host "`nAdding remote repository..." -ForegroundColor Yellow

# Remove existing remote if it exists
git remote remove origin 2>$null

# Add remote repository
git remote add origin https://github.com/Ambai-dev/my-tested-project.git
Write-Host "Remote repository added" -ForegroundColor Green

Write-Host "`nAdding all files..." -ForegroundColor Yellow
git add .

Write-Host "`nCreating commit..." -ForegroundColor Yellow
git commit -m "Initial commit: Add project files"

Write-Host "`nPushing to GitHub..." -ForegroundColor Yellow
Write-Host "Note: You may be prompted for your GitHub credentials" -ForegroundColor Cyan

# Try to push (may require authentication)
git branch -M main
git push -u origin main

Write-Host "`nDone! Your files have been pushed to GitHub." -ForegroundColor Green
Write-Host "Repository URL: https://github.com/Ambai-dev/my-tested-project" -ForegroundColor Cyan

