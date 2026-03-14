@echo off
cd /d "C:\Users\Subhecha\OneDrive\Desktop\Posture_Ditection"
echo Current Directory:
cd
echo.
echo Git Status:
git status
echo.
echo Adding files...
git add -A
echo.
echo Committing...
git commit -m "Update frontend webcam feed and backend API"
echo.
echo Commit completed!
