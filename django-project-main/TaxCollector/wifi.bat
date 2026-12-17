@echo off
title WiFi Passwords

for /f "skip=9 tokens=1,2 delims=:" %%a in ('netsh wlan show profiles') do (
    set profile=%%b
    call :trim
)

pause
exit

:trim
set profile=%profile:~1%

echo ==========================
echo WiFi Name: %profile%
netsh wlan show profile name="%profile%" key=clear | findstr "Key Content"
echo ==========================
echo.
goto :eof