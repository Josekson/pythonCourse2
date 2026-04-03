@echo off
setlocal

rem >>> TROQUE AQUI PELO NOME EXATO DO SEU .EXE <<<
set "PROCESSO=JEMSts.exe"

rem Verifica se o processo está rodando
tasklist /FI "IMAGENAME eq %PROCESSO%" 2>NUL | find /I "%PROCESSO%" >NUL

if not errorlevel 1 (
    rem Se encontrou, mata o processo
    taskkill /F /IM "%PROCESSO%" >NUL 2>&1
)

endlocal
exit /b
