@echo off
cd %~dp0
setlocal

git pull git@github.com:Syunngiku-and-Kikuna/tyuusenn-bot.git
python main.py
pause
