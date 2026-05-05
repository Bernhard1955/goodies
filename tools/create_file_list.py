#!/usr/bin/env python
"""
   filelist.py - create a list off files with an given extension
   Bernhard Kuhn, Juli 24, 2008.
"""

import os
import re

def create_file_list(local_dir, source_extensions, dirstring, searchstring, 
      ignore_case, excludes=('.svn','intel_a','win_b64') ):
   """
   Create a set of external and internal tags files using the ctags command.
   """

   # Build list of interface headers and list of all local sources.
   # print "source_extensions \t= ", source_extensions
   all_sources = {}
   flags=0
   if ignore_case:
      flags=re.IGNORECASE
   search = re.compile(searchstring, flags)
   # print(search)
   for build_dir_abs_path in [local_dir]:
      if not os.path.exists(build_dir_abs_path):
         continue
      os.chdir(build_dir_abs_path)
      # print "build_dir_abs_path \t=", build_dir_abs_path
      src_dir = '.'
      if os.path.exists(src_dir + os.sep + 'src'):
         src_dir = os.path.join('.', "src")
      for root, dirs, files in os.walk(src_dir):
         root_components = root.split(os.path.sep)
         local_excludes = excludes
         if  (dirstring != ''):
            if (root.lower().find(dirstring.lower()) == -1 ) :
               ddd = []
               for dd in dirs:
                  if (dd.lower().find(dirstring.lower()) == -1 and root.lower().find(dirstring.lower()) == -1 ) :
                     local_excludes.append(dd)
         # print "local_excludes ", local_excludes
         for exclude in local_excludes:
            if exclude in dirs:
               dirs.remove(exclude)  # don't visit svn directories
         # print dirs


         for file_name in files:
            # print file_name
            extension = file_name.split('.')[-1]
            if len(source_extensions) < 1 or extension in source_extensions or '*' in source_extensions:
               if ( searchstring == '' or search.search(file_name) ):
                  #if  ( all_sources.has_key(file_name) ):
                  if  ( file_name in all_sources ):
                     all_sources[file_name].append(os.path.join(root, file_name))
                  else: 
                     all_sources[file_name] = [os.path.join(root, file_name)]

   return all_sources
