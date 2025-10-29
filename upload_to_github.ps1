# GitHub Upload Script
# Run this after creating your GitHub repository

# Configuration - REPLACE THESE VALUES
$GITHUB_USERNAME = "your-github-username"
$REPO_NAME = "shushrut-ai-dermatology"

Write-Host "=== Shushrut AI - GitHub Upload ===" -ForegroundColor Cyan
Write-Host ""

# Check if git is initialized
if (-not (Test-Path ".git")) {
    Write-Host "Error: Git repository not initialized!" -ForegroundColor Red
    exit 1
}

# Set branch name
Write-Host "Setting main branch..." -ForegroundColor Yellow
git branch -M main

# Add remote
Write-Host "Adding GitHub remote..." -ForegroundColor Yellow
git remote add origin "https://github.com/$GITHUB_USERNAME/$REPO_NAME.git"

# Push to GitHub
Write-Host "Pushing to GitHub..." -ForegroundColor Yellow
git push -u origin main

Write-Host ""
Write-Host "=== Upload Complete! ===" -ForegroundColor Green
Write-Host "View your repository at: https://github.com/$GITHUB_USERNAME/$REPO_NAME" -ForegroundColor Cyan
