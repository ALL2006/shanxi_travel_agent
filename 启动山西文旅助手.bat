@echo off
title 山西文旅智能助手

echo.
echo ===============================================
echo           山西文旅智能助手 v2.0
echo ===============================================
echo.

REM 检查Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [错误] 未检测到Python，请先安装Python 3.8或更高版本
    echo 下载地址: https://www.python.org/downloads/
    pause
    exit /b 1
)

REM 检查并激活虚拟环境
if exist ".venv\Scripts\activate.bat" (
    echo [信息] 激活虚拟环境...
    call .venv\Scripts\activate.bat
)

REM 启动统一入口
python start.py

pause