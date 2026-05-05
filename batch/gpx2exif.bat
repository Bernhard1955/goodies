@echo off

rem   gpx2exif -z -2h --no-update-images --kml_thumbnail_size 200 20220911_090929-t.gpx . -k 20220911_090929-t.kml

python c:\Python3\Scripts\gpx2exif.exe image %*
rem python c:\Users\Bernhard\home\GIT\gpx2exif\pyinstaller_bootstrap\main.py image %*

