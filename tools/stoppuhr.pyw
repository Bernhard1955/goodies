from tkinter import *
import string
import time
class Stoppuhr :
   def __init__(self):
      self.started = False
      self.stopped_time = 0
      self.paused = False
      self.wd = Tk()
      self.frm = Frame()
      self.frm.grid()

      self.startstopButton = Button(self.frm, text = "Start", command=self.start_stop,width=7)
      self.startstopButton.grid(row=0,column=0)
      self.Label = Label(self.frm, text = "0.0s",width=7)
      self.Label.grid(row=0,column=1)
      self.pauseButton = Button(self.frm, text = "Pause", command=self.pause,width=7)
      self.pauseButton.grid(row=0,column=2)
      self.wd.mainloop()

   def start_stop(self) :
      if self.started : 
         self.started = False
         self.startstopButton['text'] = "Start"
         self.Label['text'] = "%.2fs" % ((time.time() - self.time + self.stopped_time))
      else :
         self.started = True
         self.stopped_time = 0
         self.paused = False
         self.pauseButton['text'] = "Pause"
         self.startstopButton['text'] = "Stopp"
         self.time = time.time()
         self.secs()

   def pause(self) :
      if self.started :
         if self.paused :
            self.time = time.time()
            self.paused = False
            self.pauseButton['text'] = "Pause"
            self.secs()
         else :
            self.stopped_time = self.stopped_time + time.time() - self.time
            self.paused = True
            self.pauseButton['text'] = "Weiter"
         
   def secs(self) :
      if self.started :
         if not self.paused:
            self.Label['text'] = "%.2fs" % ((time.time() - self.time + self.stopped_time))
            self.startstopButton.after(100, self.secs)


uhr = Stoppuhr()
