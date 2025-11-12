import pyautogui
import pynput
import tkinter

click = False
def clicked():
     global click
     ck = int(txt2.get())
     tsm = float(float(txt.get())/1000)
     if click == False:
          click = True
          btn['text']= "    完成    "
          btn['bg']="green"
          width,height = pyautogui.size()
          with pynput.mouse.Events() as event:
               for i in event:
                    if isinstance(i, pynput.mouse.Events.Click):
                         if i.pressed and ck:
                              if str(i.button) == 'Button.left':
                                   pyautogui.click(pyautogui.position(), interval=tsm, clicks=ck)
                              if str(i.button) == 'Button.middle':
                                   pyautogui.click(pyautogui.position(), interval=tsm, clicks=ck, button='middle')
                              if str(i.button) == 'Button.right':
                                   pyautogui.click(pyautogui.position(), interval=tsm, clicks=ck, button='right')
                              return True
     if click == True:
          click = False
          btn['text']= "    开始    "
          btn['bg']="red"
          return True

window = tkinter.Tk()
window.title("鼠标连点器")
window.geometry("320x90")
window.resizable(False, False)
lbl = tkinter.Label(window, text="      时隔  ", font=("Arial Bold", 14))
lbl.grid(column=0, row=0, ipady = 10)

txt = tkinter.Spinbox(window, from_ = 1, to = 10000, width=5, font=('Arial Bold', 14))
txt.grid(column=1, row=0)

t = tkinter.Label(window, text="  毫秒\t", font=("Arial Bold", 14))
t.grid(column=2, row=0)

lbl2 = tkinter.Label(window, text="      次数  ", font=("Arial Bold", 14))
lbl2.grid(column=0, row=1,)

var = tkinter.IntVar()
var.set(100)
txt2 = tkinter.Entry(window, width = 6, font=('Arial Bold', 14), textvariable=var)
txt2.grid(column=1, row=1,)
txt2.focus()

btn = tkinter.Button(window, text= "    开始    ", command=clicked, bg="red")
btn.grid(column=2, row=1)

window.mainloop()
