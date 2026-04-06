import tkinter as tk
from tkinter import ttk
import time
import pytz

class DigitalClock:
    def __init__(self, root):
        self.root = root
        self.root.title('Digital Clock')
        self.label = ttk.Label(root, font=('calibri', 40, 'bold'), foreground='black')
        self.label.pack(anchor='center')
        self.update_clock()  

    def update_clock(self):
        timezones = ['UTC', 'America/New_York', 'Europe/London', 'Asia/Tokyo']
        now = time.time()
        utc_time = time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime(now))

        display_time = 'UTC: ' + utc_time + '\n'
        for tz in timezones:
            local_time = time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(now + pytz.timezone(tz).utcoffset(None).total_seconds()))
            display_time += f'{tz}: ' + local_time + '\n'

        self.label.config(text=display_time)
        self.root.after(1000, self.update_clock)  

if __name__ == '__main__':
    root = tk.Tk()
    clock = DigitalClock(root)
    root.mainloop()