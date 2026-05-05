@echo off
start /b python -m http.server 8080
"C:\Program Files\Mozilla Firefox\firefox.exe" -new-tab http://localhost:8080
