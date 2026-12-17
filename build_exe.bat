@echo off
setlocal
chcp 65001 >nul
cd /d "%~dp0"

echo ============================================================
echo   PCB PDF Multiplier - Hizli Standalone (.exe) Derleyici
echo ============================================================

set "PY_EXE="
if exist "%~dp0.qtcreator\Python_3_14_3venv\Scripts\python.exe" (
    set "PY_EXE=%~dp0.qtcreator\Python_3_14_3venv\Scripts\python.exe"
) else if exist "%~dp0.venv\Scripts\python.exe" (
    set "PY_EXE=%~dp0.venv\Scripts\python.exe"
) else if exist "%~dp0venv\Scripts\python.exe" (
    set "PY_EXE=%~dp0venv\Scripts\python.exe"
) else (
    set "PY_EXE=python"
)

echo Kullanilan Python: %PY_EXE%

"%PY_EXE%" -m PyInstaller --version >nul 2>&1
if errorlevel 1 (
    echo [HATA] PyInstaller bulunamadi. Yuklemek icin:
    echo   "%PY_EXE%" -m pip install pyinstaller
    exit /b 1
)

if exist "dist\PCB_Multiplier.exe" del /f /q "dist\PCB_Multiplier.exe"
if exist "dist\PCB_Multiplier" rmdir /s /q "dist\PCB_Multiplier"
if exist "build\PCB_Multiplier" rmdir /s /q "build\PCB_Multiplier"

echo.
echo [1/2] PyInstaller --onedir derlemesi baslatiliyor...
"%PY_EXE%" -m PyInstaller ^
    --onedir ^
    --windowed ^
    --noconfirm ^
    --clean ^
    --name PCB_Multiplier ^
    --icon "app_icon.ico" ^
    --add-data "app_icon.ico;." ^
    --add-data "app_icon.png;." ^
    --exclude-module PySide6.QtWebEngineCore ^
    --exclude-module PySide6.QtWebEngineWidgets ^
    --exclude-module PySide6.QtWebEngineQuick ^
    --exclude-module PySide6.QtQml ^
    --exclude-module PySide6.QtQuick ^
    --exclude-module PySide6.Qt3DCore ^
    --exclude-module PySide6.QtMultimedia ^
    --exclude-module PySide6.QtPdf ^
    --exclude-module PySide6.QtNetwork ^
    --exclude-module onnxruntime ^
    --exclude-module pymupdf4llm ^
    --exclude-module pymupdf_layout ^
    --exclude-module networkx ^
    --exclude-module PIL ^
    --exclude-module tkinter ^
    mainwindow.py

if errorlevel 1 (
    echo [HATA] PyInstaller derlemesi basarisiz oldu!
    exit /b 1
)

echo.
echo [2/2] Kullanilmayan Qt QML/Quick/Pdf/ceviri dosyalari temizleniyor...
set "PS6_DIR=dist\PCB_Multiplier\_internal\PySide6"
if exist "%PS6_DIR%\translations" rmdir /s /q "%PS6_DIR%\translations"
if exist "%PS6_DIR%\plugins\platforminputcontexts" rmdir /s /q "%PS6_DIR%\plugins\platforminputcontexts"
if exist "%PS6_DIR%\plugins\imageformats\qpdf.dll" del /f /q "%PS6_DIR%\plugins\imageformats\qpdf.dll"
for %%F in (
    opengl32sw.dll
    Qt6Pdf.dll
    Qt6Quick.dll
    Qt6Qml.dll
    Qt6QmlMeta.dll
    Qt6QmlModels.dll
    Qt6QmlWorkerScript.dll
    Qt6VirtualKeyboard.dll
    Qt6Network.dll
) do (
    if exist "%PS6_DIR%\%%F" del /f /q "%PS6_DIR%\%%F"
)

if exist "build" rmdir /s /q "build"
if exist "PCB_Multiplier.spec" del /f /q "PCB_Multiplier.spec"

echo.
echo [TAMAMLANDI] Uygulama hazir:
echo   %~dp0dist\PCB_Multiplier\PCB_Multiplier.exe
endlocal
