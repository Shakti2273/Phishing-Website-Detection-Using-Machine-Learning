@echo off
title PhishGuard — EXE Builder
color 0B

echo.
echo  ==========================================
echo    PhishGuard — Converting to .EXE
echo  ==========================================
echo.

REM ── Step 1: Check Python ──────────────────────────────────────────────────
echo [1/5] Checking Python...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo  ERROR: Python not found. Please install Python 3.11+
    pause
    exit /b 1
)
echo  Python found.

REM ── Step 2: Install dependencies ─────────────────────────────────────────
echo.
echo [2/5] Installing required packages...
pip install pyinstaller flask scikit-learn pandas numpy --quiet
if %errorlevel% neq 0 (
    echo  ERROR: Failed to install packages.
    pause
    exit /b 1
)
echo  Packages installed.

REM ── Step 3: Train the model if not already trained ───────────────────────
echo.
echo [3/5] Checking for trained model...
if not exist "model\phishing_model.pkl" (
    echo  No model found. Training now...
    python train_model.py
    if %errorlevel% neq 0 (
        echo  ERROR: Model training failed.
        pause
        exit /b 1
    )
    echo  Model trained successfully.
) else (
    echo  Model already exists. Skipping training.
)

REM ── Step 4: Build the EXE ────────────────────────────────────────────────
echo.
echo [4/5] Building EXE with PyInstaller...
echo  This may take 2-5 minutes. Please wait...
echo.
pyinstaller phishguard.spec --clean --noconfirm
if %errorlevel% neq 0 (
    echo  ERROR: PyInstaller build failed. See above for details.
    pause
    exit /b 1
)

REM ── Step 5: Done ─────────────────────────────────────────────────────────
echo.
echo  ==========================================
echo    BUILD SUCCESSFUL!
echo  ==========================================
echo.
echo  Your EXE is located at:
echo    dist\PhishGuard.exe
echo.
echo  Double-click PhishGuard.exe to run!
echo  It will open automatically in your browser.
echo.
pause
