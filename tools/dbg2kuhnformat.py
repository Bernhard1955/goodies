#!/usr/bin/env python
"""
   dbg2kuhnformat.py -  read debug output and create kuhn format
   Bernhard Kuhn, November, 2013.
"""

import optparse
import string

import fileinput



def print_error(message):
   """ print error message, help and exit. """
   print("Error:", message)
   parser.print_help()
   sys.exit(1)

def n_bp(mult):
   n = -int(mult[0])
   for i in mult:
      n = n + int(i)
   return n

def prepare_lines():
   if ( str == "" ):
      print(" no search string passed")
      return
   lines = []
   for ll in fileinput.input():
      lines.append(ll)
   
   new_lines = []
   start = 1
   i = 0
   found = 0
   splsrf = False
   surf_keys = ['dim', 'u_ord', 'u_mult', 'u_val', 'v_ord', 'v_mult', 'v_val', 'coeff']
   surf = {'dim':[], 'u_ord':[], 'u_mult':[], 'u_val':[], 'v_ord':[], 'v_mult':[], 'v_val':[], 'coeff':[]}
   spline = False
   spl_keys = ['dim', 'ord', 'mult', 'val', 'coeff']
   spl = {'dim':[], 'ord':[], 'mult':[], 'val':[], 'ord':[], 'mult':[], 'val':[], 'coeff':[]}
   
   i=0
   while i < len(lines):
      line = lines[i]
      i = i+1
      #print "line[",i,"]", line
      if line.find('dim_') > -1:
         surf['dim'].append(line.split('\t')[-2]) 
         spl['dim'].append(line.split('\t')[-2]) 
      if line.find('bspl_') > -1 or line.find('spl_') > -1:
         #print " bspl_ found"
         if line.find('bspl_u_') > -1:
            splsrf = True
            if line.find('bp_mult_') > -1:
               if lines[i].find('[') > -1:
                  while i < len(lines):
                     line = lines[i]
                     i = i+1
                     if line.find('[') > -1:
                        surf['u_mult'].append(line.split('\t')[-2]) 
                        # print 'u_mult[',i,']= ', line.split('\t')[-2]
                     else:
                        break
                  i = i-1
            if line.find('bp_val_') > -1:
               if lines[i].find('[') > -1:
                  while i < len(lines):
                     line = lines[i]
                     i = i+1
                     if line.find('[') > -1:
                        surf['u_val'].append(line.split('\t')[-2]) 
                     else:
                        break
                  i = i-1
         elif line.find('bspl_v_') > -1:
            splsrf = True
            #print " bspl_v_ found"
            if line.find('bp_mult_') > -1:
               # print " bspl_v_.bp_mult_ found"
               if lines[i].find('[') > -1:
                  while i < len(lines):
                     line = lines[i]
                     i = i+1
                     if line.find('[') > -1:
                        surf['v_mult'].append(line.split('\t')[-2]) 
                        # print 'v_mult = ', line.split('\t')[-2]
                     else:
                        break
                  i = i-1
            if line.find('bp_val_') > -1:
               if lines[i].find('[') > -1:
                  while i < len(lines):
                     line = lines[i]
                     i = i+1
                     if line.find('[') > -1:
                        surf['v_val'].append(line.split('\t')[-2]) 
                     else:
                        break
                  i = i-1
         elif line.find('bspl_') > -1:
            spline = True
            #print " bspl_ found", line, lines[i]
            if line.find('bp_mult_') > -1:
               #print " bspl_.bp_mult_ found"
               if lines[i].find('[') > -1:
                  while i < len(lines):
                     line = lines[i]
                     i = i+1
                     if line.find('[') > -1:
                        spl['mult'].append(line.split('\t')[-2]) 
                        # print 'v_mult = ', line.split('\t')[-2]
                     else:
                        break
                  i = i-1
            if line.find('bp_val_') > -1:
               #print " bspl_.bp_val found"
               if lines[i].find('[') > -1:
                  while i < len(lines):
                     line = lines[i]
                     i = i+1
                     if line.find('[') > -1:
                        spl['val'].append(line.split('\t')[-2]) 
                     else:
                        break
                  i = i-1
      if line.find('coeff_') > -1:
         if lines[i].find('[') > -1:
            while i < len(lines):
               line = lines[i]
               i = i+1
               if line.find('[') > -1:
                  surf['coeff'].append(line.split('\t')[-2]) 
                  spl['coeff'].append(line.split('\t')[-2]) 
            i = i-1

   ERROR = False
   if splsrf:
      nbp_u = 0
      nbp_v = 0
      for key in surf_keys:
         if ( key == 'u_mult'):
            if ( len(surf[key]) < 2 ):
               print('** FEHLER bspl_u_.bp_mult_ NOK') 
               ERROR = True
            else:
               nbp_u = n_bp(surf[key])
         if ( key == 'u_val'):
            if ( len(surf[key]) < 2 ):
               print('** FEHLER bspl_u_.bp_val_ NOK') 
               ERROR = True
         if ( key == 'v_mult'):
            if ( len(surf[key]) < 2 ):
               print('** FEHLER bspl_v_.bp_mult_ NOK') 
               ERROR = True
            else:
               nbp_v = n_bp(surf[key])
         if ( key == 'v_val'):
            if ( len(surf[key]) < 2 ):
               print('** FEHLER bspl_v_.bp_val_ NOK') 
               ERROR = True
      if not ERROR:
         print('SURFA')
         print(int(surf['u_mult'][0])-1)
         print(len(surf['u_mult']))
         for val in surf['u_mult'] :
            print(val, end=' ')
         print(' ')
         for val in surf['u_val'] :
            print(val, end=' ')
         print(' ')
         print(int(surf['v_mult'][0])-1)
         print(len(surf['v_mult']))
         for val in surf['v_mult'] :
            print(val, end=' ')
         print(' ')
         for val in surf['v_val'] :
            print(val, end=' ')
         print(' ')
         if len(surf['dim']) > 0:
            print(int(surf['dim'][0]))
         else:
            print('3')
         print(nbp_u)
         print(nbp_v)
         i = 0
         for val in surf['coeff'] :
            print(val, end=' ')
            i = i+1
            if i > 2 :
               print(' ')
               i = 0
   if spline:
      nbp = 0
      dim = 3
      print("len(spl['dim']) = ",len(spl['dim']), spl['dim'])
      if len(spl['dim']) > 0:
         dim = int(spl['dim'][0])

      coeff = []
      if dim == 3:
         coeff.append(spl['coeff'])
      else:
         nspl = int((dim+1)/2)
      print("nspl = ", nspl)
      i = 0
      while i < nspl:
         coeff.append([])
         i = i + 1
      i = 0
      for val in spl['coeff'] :
         k = i/2
         coeff[k].append(val)
         i = i+1
         if dim != 3:
            if (i == 2 or i==4 or i==6 ):
               coeff[k].append(0.0)
            if (i == 5 ):
               coeff[k].append(0.0)
               coeff[k].append(0.0)
         if i == dim :
            i = 0
      ii = 0
      while ii < nspl:
         for key in spl_keys:
            if ( key == 'mult'):
               if ( len(spl[key]) < 2 ):
                  print('** FEHLER bspl_.bp_mult_ NOK') 
                  ERROR = True
               else:
                  nbp = n_bp(spl[key])
            if ( key == 'val'):
               if ( len(spl[key]) < 2 ):
                  print('** FEHLER bspl_.bp_val_ NOK') 
                  ERROR = True
         if not ERROR:
            print('CURVE')
            print(int(spl['mult'][0])-1)
            print(len(spl['mult']))
            for val in spl['mult'] :
               print(val, end=' ')
            print(' ')
            for val in spl['val'] :
               print(val, end=' ')
            print(' ')
            # dim must be 3
            print('3')
            print(nbp)
            i = 0
            for val in coeff[ii] :
               print(val, end=' ')
               i = i+1
               if i > 2 :
                  print(' ')
                  i = 0
         ii = ii+1


if __name__ == "__main__":

   parser = optparse.OptionParser(usage="usage: %prog read debug output from std in and create kuhn format for splsrf")
   (options, args) = parser.parse_args()

   prepare_lines()
