@echo off
echo Installing Indonesian Voice Pack for Windows...

echo.
echo Step 1: Checking Windows version...
ver

echo.
echo Step 2: Opening Language Settings...
start ms-settings:regionlanguage

echo.
echo Step 3: Instructions:
echo 1. Click "Add a language"
echo 2. Search for "Indonesian" or "Bahasa Indonesia"
echo 3. Install the language pack
echo 4. Go to Speech settings
echo 5. Select Indonesian voice

echo.
echo Step 4: Opening Speech Settings...
start ms-settings:speech

echo.
echo Installation instructions completed!
echo Please follow the steps above to install Indonesian voice.
pause
