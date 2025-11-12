import pyautogui
import pynput
import tkinter
import threading
import time as time_mo

click = False
def button_about(a):
     global click,btn
     if a:
          click = True
          btn['text']= "    完成    "
          btn['bg']="green"
     else:
          click = False
          btn['text']= "    开始    "
          btn['bg']="red"

#次数模式
def clicked_frequency():
     global click,txt,txt2
     if click == False:
          button_about(1)
          ck = int(txt2.get())
          tsm = float(float(txt.get())/1000)
          with pynput.mouse.Events() as event:
               for i in event:
                    if isinstance(i, pynput.mouse.Events.Click):
                         if i.pressed and ck:
                              if str(i.button) == 'Button.left':
                                   button='left'
                              if str(i.button) == 'Button.middle':
                                   button='middle'
                              if str(i.button) == 'Button.right':
                                   button='right'
                              pyautogui.click(pyautogui.position(), interval=tsm, clicks=ck, button=button)
                              return True
     if click == True:
          button_about(0)
          return True


#时间模式
def clicked_time():
     global click,txt,txt2,free,ti,tsm,tsf,button
     if click == False:
          button_about(1)
          free = True
          ti = int(txt2.get())
          tsm = float(float(txt.get())/1000)
          sdf =1
          if tsm >0.1:
               tsf = tsm-0.1
          else:
               sdf = int((1/tsm)/10/0.67)
               if sdf >13:
                    sdf = 13
               tsf = 0
          with pynput.mouse.Events() as event:
               for i in event:
                    if isinstance(i, pynput.mouse.Events.Click):
                         if i.pressed:
                              if str(i.button) == 'Button.left':
                                   button='left'
                              if str(i.button) == 'Button.middle':
                                   button='middle'
                              if str(i.button) == 'Button.right':
                                   button='right'
                              def a():
                                   global button,tsf
                                   while free:
                                        pyautogui.click(pyautogui.position(), interval=tsf, clicks=1, button=button)
                                   return True 
                              def stop():
                                   global free,ti
                                   time_mo.sleep(ti)
                                   free = False
                                   return True
                              for i in range(1,sdf+1):
                                   ad = threading.Thread(target=a)
                                   ad.start()
                              bd = threading.Thread(target=stop)
                              bd.start()
                              time_mo.sleep(ti)
                              return True
     if click == True:
          button_about(0)
          return True                     
          
#线程模式
def clicked_frequency_s():
     global click,txt,txt2
     if click == False:
          button_about(1)
          ck = int(txt2.get())
          long = int(txt.get())
          if long < 1:
               long = 1
          with pynput.mouse.Events() as event:
               for i in event:
                    if isinstance(i, pynput.mouse.Events.Click):
                         if i.pressed and ck:
                              if str(i.button) == 'Button.left':
                                   button='left'
                              if str(i.button) == 'Button.middle':
                                   button='middle'
                              if str(i.button) == 'Button.right':
                                   button='right'
                              def a():
                                   global d,c
                                   pyautogui.click(pyautogui.position(), interval = 0.001, clicks=int(ck/long), button=button)
                              for i in range(1,long+1):
                                   ad = threading.Thread(target=a)
                                   ad.start()
                              return True
     if click == True:
          button_about(0)
          return True

window = tkinter.Tk()
window.title("鼠标连点器")
window.geometry("320x110")
window.resizable(False, False)

def start(ax,vx,bx,command):
     global txt,txt2,btn,window
     lbl = tkinter.Label(window, text="      时隔  ", font=("Arial Bold", 14))
     lbl.grid(column=0, row=0, ipady = 15)

     txt = tkinter.ttk.Combobox(window, width = 4, values=(1,10,20,50,100), font=("Arial Bold", 14))
     txt.current(0)
     txt.grid(column=1, row=0)

     t = tkinter.Label(window, text="毫秒  ", font=("Arial Bold", 14))
     t.grid(column=2, row=0)
     t2 = tkinter.Label(window, text="              ", font=("Arial Bold", 14))
     t2.grid(column=3, row=0)
     
     lbl2 = tkinter.Label(window, text=ax, font=("Arial Bold", 14))
     lbl2.grid(column=0, row=1,)

     txt2 = tkinter.ttk.Combobox(window, width = 4, values=(10,20,50,100,200,300,400,500,600,700,800,900,1000,1200,2000,5000), font=('Arial Bold', 14))
     txt2.current(vx)
     txt2.grid(column=1, row=1,)

     lbl3 = tkinter.Label(window, text=bx, font=("Arial Bold", 14))
     lbl3.grid(column=2, row=1,)
          
     btn = tkinter.Button(window, text= "    开始    ", command=command, bg="red")
     btn.grid(column=3, row=1)

def frequency():
     start(ax = "      次数  ",
           vx = int(9),
           bx = "次     ",
           command = clicked_frequency)
     
def time():
     start(ax = "      时间  ",
           vx = int(0),
           bx = "秒     ",
           command = clicked_time)
     
def frequency_s():
     global lbl,txt,t,t2,window
     start(ax = "      次数  ",
           vx = int(13),
           bx = "次     ",
           command = clicked_frequency_s)
     
     lbl = tkinter.Label(window, text="      线程  ", font=("Arial Bold", 14))
     lbl.grid(column=0, row=0, ipady = 10)

     txt = tkinter.ttk.Combobox(window, width = 4, values=(2,3,4,5), font=("Arial Bold", 14))
     txt.current(0)
     txt.grid(column=1, row=0)

     t = tkinter.Label(window, text="        ", font=("Arial Bold", 14))
     t.grid(column=2, row=0)
     t2 = tkinter.Label(window, text="(过大可能卡顿)", font=("宋体", 8), fg="red")
     t2.grid(column=3, row=0)
     
frequency()

#菜单
f = tkinter.Menu(window)#创建根菜单
window['menu']=f#顶级菜单关联根窗体

f1=tkinter.Menu(f)#创建子菜单
f1=tkinter.Menu(f,tearoff=False)
f1.add_command(label='次数模式', command = frequency)#子菜单栏
f1.add_command(label='时间模式', command = time)
f1.add_command(label='线程模式', command = frequency_s)

f.add_cascade(label='设置',menu=f1)#创建顶级菜单栏，并关联子菜单

window.mainloop()
