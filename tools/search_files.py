#!/usr/bin/env python
"""
   search_files.py -  search files with given extension, given string in file name
                      and given sring in content.
   Bernhard Kuhn
"""

# Python 2 and 3:
from __future__ import print_function

import os
import sys
import optparse
import string
import re

import create_file_list

def print_error(message):
   """ print error message, help and exit. """
   print("Error:", message)
   parser.print_help()
   sys.exit(1)

def search_string(file_list, str, ignore_case, exclude):
   if ( str == "" ):
      print(" no seach string passed")
      return
   if verbose == True: print(str)
   dir = os.getcwd()
   for (name, files) in list(file_list.items()):
      for file in files :
         #st = string.lower(str)
         #nn  = string.lower(name).split('.')[0]
         st = str.lower()
         nn  = name.lower().split('.')[0]

         if not exclude  or (nn != st) :
            try:

               if sys.version_info >= (3,0,0) :
                  ff = open(file, "r", encoding='iso-8859-1' )
                  #ff = open(file, "r", encoding='cp437' ) # Codepage 437 is the original DOS encoding. All codes are defined
               else :   
                  ff = open(file, "r" )

               lines = ff.readlines()
               ff.close()
               i = 0
               for line in lines:
                  line = line.rstrip()
                  i = i+1
                  if re.search(str,line,re.I if ignore_case else 0) != None:
                     print("%s +%i %s"% (os.path.normpath(os.path.join(dir, file)), i,  line) )
            except:
               print('ERROR open("%s", "r")'%file)

if __name__ == "__main__":

   parser = optparse.OptionParser(usage="usage: %prog \n search string in all file with extension ext, exclude svn dirs ")
   parser.add_option(
      "-e",  dest="extensionstring", default="h F f c cpp cxx dic iid tsrc d uiD uiG uiM uiP uiS uiW xml sypintro sypstyle CATNls CATRsc", type="string", 
      help="search files with extensions. Default: %default")
   parser.add_option(
      "-f",  dest="filestring",
      help="search files wich contains string in filename (case sensitive)")
   parser.add_option(
      "-D",  dest="dirstring",
      help="search files in directories wich contains string in directory name (case sensitive)")
   parser.add_option(
      "-n",  action="store_true", dest="exclude", default=False,
      help="do not search file wich contains search string in file name)")
   parser.add_option(
      "-i",  action="store_true", dest="ignore_case", default=False,
      help="ignore case in search string")
   parser.add_option(
      "-d",  dest="directory", default="", type="string", 
      help="search in directory dir")
   parser.add_option(
      "-s",  dest="searchstring", default="", type="string", 
      help="search string in files")
   parser.add_option(
      "--exclude",  dest="excludes", default=".svn intel_a win_b64", type="string", 
      help="exclude directories, default = .svn intel_a win_b64")
   parser.add_option(
      "--silent",  action="store_true", dest="silent", default=False,
      help="silent mode, default = False")
   (options, args) = parser.parse_args()


   verbose = not options.silent
   if verbose == True: print("verbose, ", verbose)

   if options.extensionstring :
      extensionstring = options.extensionstring

   if verbose == True: print("extensions, ", extensionstring)
   extensions = extensionstring.split()

   filestring = ""
   if options.filestring :
      filestring = options.filestring
   if verbose == True: print("filestring, ", filestring)

   dirstring = ""
   if options.dirstring :
      dirstring = options.dirstring
   if verbose == True: print("dirstring, ", dirstring)

   str = ""
   if options.searchstring :
      str = options.searchstring
      if verbose == True: print("searchstring, ", str)

   excludes = ""
   if options.excludes :
      excludes = options.excludes
   if verbose == True: print("excludes, ", excludes)
   excludes = excludes.split()

   
   dir = "./"
   if options.directory :
      dir = options.directory
   if verbose == True: print("directory, ", dir)


   file_list = create_file_list.create_file_list(dir, extensions, dirstring, filestring, options.ignore_case, excludes)
   if str == "" : 
      dir = os.getcwd()
      for (name, files) in list(file_list.items()) :
         for file in files :
            print(os.path.normpath(os.path.join(dir, file)))
   else :
      search_string(file_list, str, options.ignore_case, options.exclude)
