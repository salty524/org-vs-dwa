@echo off
setlocal
chcp 65001 >nul
set PYTHONUTF8=1
set PYTHONIOENCODING=utf-8
set PYTHONUNBUFFERED=1

cd /d "%~dp0" || exit /b 1

echo [%date% %time%] Start DQX price update

git pull --rebase --autostash
if errorlevel 1 (
    echo [ERROR] git pull failed.
    exit /b 1
)

python scrape.py
if errorlevel 1 (
    echo [ERROR] scrape.py failed.
    exit /b 1
)

python scrape_dogdra.py
if errorlevel 1 (
    echo [ERROR] scrape_dogdra.py failed.
    exit /b 1
)

python scrape_flower.py
if errorlevel 1 (
    echo [ERROR] scrape_flower.py failed.
    exit /b 1
)

git add data.json
git diff --cached --quiet
if errorlevel 1 (
    git commit -m "Updated"
    if errorlevel 1 (
        echo [ERROR] git commit failed.
        exit /b 1
    )
    git push
    if errorlevel 1 (
        echo [ERROR] git push failed.
        exit /b 1
    )
    echo [%date% %time%] Pushed updated data.json to GitHub.
) else (
    echo [%date% %time%] No price changes detected.
)

exit /b 0
