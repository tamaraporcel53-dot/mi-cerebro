@echo off
cd /d "%~dp0"
echo Deja esta ventana abierta mientras mostras la pagina.
start "" "http://localhost:5518/beautystore/index.html"
python -m http.server 5518 --bind 127.0.0.1
pause
