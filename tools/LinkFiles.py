#!/usr/bin/env python
"""
   filelist.py - create a list off files with an given extension
   Bernhard Kuhn, Juli 24, 2008.
"""

import os
import sys
import optparse
import subprocess
import string
import re

def print_error(message):
   """ print error message, help and exit. """
   print("Error:", message)
   parser.print_help()
   sys.exit(1)


def mklnk(flist):
   print(flist)
   cwd = os.getcwd()
   dr = ''
   for ff in flist:
      extension = ff.split('.')[-1]
      if extension == 'txt':
         dr = ff.split('.')[0]
         if ( not os.path.isdir(dr) ):
            try:
               os.mkdir(dr)
            except (IOError, os.error) as why:
              print( 'LinkFiles', "Kann Ordner ", dr, " nicht erstellen" )
      tt = ''
      pfad = os.path.join(cwd,dr)
      with open(ff) as f:
         for line in f.readlines():
            no = tt.join(e for e in line
                  if (e.encode() != '00' 
                     and e.encode() != 'ff'
                     and e.encode() != 'fe' ) )
            print('---------------', no)
            no = no[0:-1]
            nn = no.split('\\')[-1]
            if nn != '':
               nn = os.path.join(pfad, nn)
               print(nn, no)
               if os.path.exists(nn):
                  print(nn, ' existiert bereits')
               else:
                  cmd = 'mklink /H ' + nn +' '+ no
                  print(cmd)
                  os.system(cmd)
   return 

if __name__ == "__main__":


   parser = optparse.OptionParser(usage="usage: %prog [file] link files listet in txt dateien to local dir file base name")
   (options, args) = parser.parse_args()

   if len(args) == 0:
      parser.print_help()
      sys.exit(1)

   mklnk(args)
