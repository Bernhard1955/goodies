import os
import optparse
from tkinter import *

import datetime
import time
def print_error(message):
    """ print error message, help and exit. """
    print("Error:", message)

def NamenListe(datei, namen):

    if os.path.exists(datei):
       file_ptr = open(datei, 'r')
       lines = file_ptr.read()
       for line in lines.splitlines():
          if ( len(line.split(';')) > 1):
             name = line.split(';')[0].strip()
             info = line.split(';')[1:]
             namen[name] = info
       file_ptr.close()

def termine(namen, gestern, heute, bald, delta):
    today = datetime.datetime.today().timetuple()[7]
    dateheute = time.strftime('%m%d',datetime.datetime.today().timetuple())
    weekday = datetime.datetime.today().weekday()
    for name in list(namen.keys()):
       info = namen[name]
       if ( len(info[0].split('.')) > 1):
          mon = 1
          day = 1
          try:
             mon = int(info[0].split('.')[1])
          except : print(info[0])
          try: day = int(info[0].split('.')[0])
          except : print("Falsches Datum", info[0])
          try : geburtstag = datetime.date(1900, mon, day)
          except : print("Falsches Datum", info[0])
          tag = geburtstag.timetuple()[7]
          dategeb = time.strftime('%m%d',geburtstag.timetuple())
          if ( weekday == 0 ):
             if (today > tag and tag > today -3):
                gestern[name] = (tag, info)
          if ( dategeb == dateheute ):
             heute[name] = info
          elif ( today <= tag and tag < today + delta ):
             bald[name] = (tag,info)
       else:
          print("Falscher eintrag", info)


class Geburtstage:
    def __init__(self):

       parser = optparse.OptionParser(usage="usage: %prog [mod]")
       parser.add_option(
          "-d", dest="datei", help="Datei mit Geburtstdaten default=%default")
       parser.add_option(
          "-t", dest="diff", default=14, help="svn revision.  default=%default")
       (options, args) = parser.parse_args()

       #print ('sys.argv(), ',sys.argv)
       #print (options)

       my_name = sys.argv[0]

       if options.datei :
          datei = options.datei
       else:
          datei = '../text/Geburtstage_kuhn.csv'
          datei = os.path.join(os.path.split(my_name)[0], datei)
       delta = int(options.diff)

       namen = {}
       NamenListe(datei, namen)

       gestern = {}
       heute = {}
       bald = {}
       '''
       try:
         f = open(self.inifile, 'w')
       except (IOError, os.error) as why:
         showwarning( 'BilderSave', "Probleme bei open ini file in _del__: %s \n " % why)
       '''
       termine(namen, gestern, heute, bald, delta)
       #print namen, gestern, heute, bald

       if ( len(gestern) > 0 or len(heute) > 0 or len(bald) > 0 ):
          self.wd = Tk()
          self.wd.title('Geburtstage')
          self.wd.geometry('+200+100')

          if ( len(gestern) > 0):
             hight = len(gestern)
             self.frm0 = Frame(self.wd, relief=RIDGE, borderwidth=2)
             self.frm0.grid(row=0)
             self.frm1= Frame(self.wd)
             self.frm1.grid(row=1)
             self.labelgestern = Label(self.frm0, text='Wochenende:', font=("Helvetica", 16))
             self.listgestern = Listbox(self.frm1, width=70, height=hight, background="white", font=("Helvetica", 12))

             self.labelgestern.grid(column=0, row=0)
             self.listgestern.grid(column=0, row=1)

             liste = []
             for name in list(gestern.keys()):
                tag = gestern[name][0]
                liste.append((tag, name, gestern[name]))
             liste.sort()

             for item in liste:
                if ( len(item[2][1]) > 1 ):
                   self.listgestern.insert(END, item[2][1][0] + ' ' + item[1] + ' ' + item[2][1][1])
                else:
                   self.listgestern.insert(END, item[2][1][0] + ' ' + item[1] + ' ' + "Geburtstag ")
          if ( len(heute) > 0):
             hight = len(heute)
             self.frm2 = Frame(self.wd, relief=RIDGE, borderwidth=2)
             self.frm2.grid(row=3)
             self.frm3 = Frame(self.wd)
             self.frm3.grid(row=4)
             self.labelheute = Label(self.frm2, text='Heute:', font=("Helvetica", 16))
             self.listheute = Listbox(self.frm3, width=70, height=hight, background="red", font=("Helvetica", 15))
             self.labelheute.grid(column=0, row=0)
             self.listheute.grid(column=0, row=1)

             for name in list(heute.keys()):
                if (  len(heute[name][0]) > 1 ):
                   self.listheute.insert(END, name+ " " + heute[name][0])
                else:
                   self.listheute.insert(END, name+ " hat heute Geburtstag")

          if ( len(bald) > 0):
             hight = len(bald)
             self.frm4 = Frame(self.wd, relief=RIDGE, borderwidth=2)
             self.frm4.grid(row=6)
             self.frm5 = Frame(self.wd)
             self.frm5.grid(row=7)
             self.labelbald = Label(self.frm4, text='Bald:', font=("Helvetica", 16))
             self.listbald = Listbox(self.frm5, width=70, height=hight, background="white", font=("Helvetica", 12))

             self.labelbald.grid(column=0, row=0)
             self.listbald.grid(column=0, row=1)

             liste = []
             for name in list(bald.keys()):
                tag = bald[name][0]
                liste.append((tag, name, bald[name]))
             liste.sort()

             for item in liste:
                if ( len(item[2][1]) > 1 ):
                   self.listbald.insert(END, item[2][1][0] + ' ' + item[1] + ' ' + item[2][1][1])
                else:
                   self.listbald.insert(END, item[2][1][0] + ' ' + item[1] + ' ' + "Geburtstag ")

          #Fenster-Mainloop
          self.wd.mainloop()

Geburtstage()
