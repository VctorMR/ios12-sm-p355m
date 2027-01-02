@echo off
rem p355m.cmd ORDEN ... : Windows. Sin orden sale el menu. Pone Python y fastboot al lado si faltan (pregunta antes)
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0p355m.ps1" %*
if "%~1"=="" pause
