@echo off

setlocal


set tmp_file=%tmp%\vim_tags.bat
rem python %~dp0\..\tools\vimtags.py -n %* > %tmp_file%
call %~dp0\..\..\vimfiles\bin\vimtags.py -n %* > %tmp_file%
if "%errorlevel%" == "0" (
   call %tmp_file%
   )
rm %tmp_file%

set pwd=%CD%
set is_a_directory=
chdir %* > nul 2>&1
if "%errorlevel%" == "0" (
   set is_a_directory=dir
   )
chdir %pwd%
 
set tmp_file=%tmp%\vim_args.bat
python %~dp0\..\tools\vimfilename.py %* > %tmp_file%
call %tmp_file%
rem rm %tmp_file%

if "%is_a_directory%" == "dir" (
   start gvim -c "botright 80vnew" --cmd ":set columns=100" --cmd ":set lines=50" %vimargs%
   ) else (
   start gvim --cmd ":set columns=80" --cmd ":set lines=50" %vimargs%
   )

   
