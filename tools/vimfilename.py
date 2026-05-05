"""
   vimfilename.py -  compare sources.
   Bernhard Kuhn, Maerz 22, 2007.
"""
import optparse
import create_file_list

if __name__ == "__main__":
   parser = optparse.OptionParser(usage="usage: %prog [args]")
   parser.add_option(
      "-d", action="store_true", dest="diff", default=False,
      help="Show diffs. default=%default")
   parser.add_option(
      "-s", dest="search", type="string", 
      help="search files containigg string in fielname")
   (options, args) = parser.parse_args()

   returnArgs = ''
   if options.diff:
      returnArgs += '-d '

   if options.search:
      print(options.search)
      flst =  create_file_list.create_file_list(local_dir='.', source_extensions=('h', 'cpp'), dirstring='', searchstring=options.search, ignore_case=True)
      for files in list(flst.values()) :
         for file in files:
            returnArgs += file + ' '

   if len(args) < 1 : returnArgs += "."
   for arg in args:
      if (  arg.rfind('(' ) != -1 ):
         s = arg.split('(')
         s[1] = s[1].replace(')','')
         returnArgs += s[0]+' '
         returnArgs +='+'+s[1]+' '
      if (  arg.rfind(':' ) > 1 ):
         s = arg.split(':')
         returnArgs += s[0]+' '
         returnArgs +='+'+s[1]+' '
      else:
         if arg == ':' :
            returnArgs += '+'
         else:
            returnArgs += arg+' '
   print("set vimargs="+returnArgs)
