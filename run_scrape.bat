@echo off
setlocal
chcp 65001 >nul
set PYTHONUTF8=1
set PYTHONIOENCODING=utf-8
set PYTHONUNBUFFERED=1

cd /d "%~dp0" || exit /b 1

rem ProcDeck restarts this job when it fails. After a failed run, exit quickly for 10 minutes
rem so that ProcDeck gives up instead of fetching every page again and again.
powershell -NoProfile -Command "$f = Get-Item -LiteralPath .run_failed -Force -ErrorAction SilentlyContinue; if ($f -and $f.LastWriteTime -gt (Get-Date).AddMinutes(-10)) { exit 1 } else { exit 0 }"
if errorlevel 1 (
    echo [ERROR] The last run failed less than 10 minutes ago. Delete .run_failed to retry now.
    exit /b 1
)

echo [%date% %time%] Start DQX price update

git pull --rebase --autostash
if errorlevel 1 (
    echo [ERROR] git pull failed.
    exit /b 1
)

rem Exit code 3 means that no price could be fetched. The previous prices are kept and data.json
rem records the failure, so publish it first and report the error at the end.
set NO_PRICES=

python scrape.py
if errorlevel 3 (
    echo [ERROR] scrape.py could not fetch any prices.
    set NO_PRICES=1
) else if errorlevel 1 (
    echo [ERROR] scrape.py failed.
    >.run_failed echo %date% %time%
    exit /b 1
)

python scrape_dogdra.py
if errorlevel 3 (
    echo [ERROR] scrape_dogdra.py could not fetch any prices.
    set NO_PRICES=1
) else if errorlevel 1 (
    echo [ERROR] scrape_dogdra.py failed.
    >.run_failed echo %date% %time%
    exit /b 1
)

python scrape_flower.py
if errorlevel 3 (
    echo [ERROR] scrape_flower.py could not fetch any prices.
    set NO_PRICES=1
) else if errorlevel 1 (
    echo [ERROR] scrape_flower.py failed.
    >.run_failed echo %date% %time%
    exit /b 1
)

rem Keep these checks flat: "exit /b 1" inside nested blocks reached ProcDeck as exit code 0.
set CHANGED=
git add data.json
git diff --cached --quiet
if errorlevel 1 set CHANGED=1

if defined CHANGED git commit -m "Updated"
if errorlevel 1 (
    echo [ERROR] git commit failed.
    >.run_failed echo %date% %time%
    exit /b 1
)

if defined CHANGED git push
if errorlevel 1 (
    echo [ERROR] git push failed.
    >.run_failed echo %date% %time%
    exit /b 1
)

if defined CHANGED (
    echo [%date% %time%] Pushed updated data.json to GitHub.
) else (
    echo [%date% %time%] No price changes detected.
)

if defined NO_PRICES (
    echo [ERROR] Some prices could not be fetched at all. Check whether the site has changed.
    >.run_failed echo %date% %time%
    exit /b 1
)

if exist .run_failed del .run_failed
exit /b 0
