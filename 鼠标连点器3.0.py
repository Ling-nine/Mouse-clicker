import pyautogui
import pynput
from pynput.keyboard import Key,Listener
import tkinter
import threading
import time as time_mo

click = False

#界面
window = tkinter.Tk()
window.title("鼠标连点器")
window.geometry("320x110")
window.resizable(False, False)

#菜单
f = tkinter.Menu(window)#创建根菜单
window['menu']=f#顶级菜单关联根窗体
'''
#关闭
def on_closing():
     window.destroy()
     sys.exit()
window.protocol("WM_DELETE_WINDOW", on_closing)
'''
def button_about(a):
     global click,btn
     if a == 1:
          click = True
          btn['text']= "    完成    "
          btn['bg']="green"
     elif a == 0:
          click = False
          btn['text']= "    开始    "
          btn['bg']="red"
     elif a == 2:
          click = True
          btn['text']= "    完成    "
          btn['bg']="yellow"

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
                                   threading.Thread(target=a).start()
                              threading.Thread(target=stop).start()
                              time_mo.sleep(ti)
                              return True
     if click == True:
          button_about(0)
          return True                     

#按键模式
def clicked_key():
     global free,click,txt,txt2,t2
     cb = t2.get()
     ck = str(txt2.get())
     if click == True:
          button_about(0)
          free = False
          pynput.keyboard.Controller().press(ck) #按下按键
          pynput.keyboard.Controller().release(ck) #松开按键
          pynput.keyboard.Controller().press(Key.backspace) #按下backspace
          pynput.keyboard.Controller().release(Key.backspace) #松开backspace
          #一按一松真正停止监听
          return True

     if click == False:
          button_about(2)
          free = True
          tsm = str(txt.get())
          def ak():
               if cb == '左键':
                    button = pynput.mouse.Button.left
               if cb == '右键':
                    button = pynput.mouse.Button.right
               if cb == "中键":
                    button = pynput.mouse.Button.middle
               def on_press(key):
                    if free == False: 
                         return True
                    if str(key) == "'"+ck+"'":
                         pynput.mouse.Controller().click(button)
               def on_release(key):
                    if free == False:
                         return False

               #监听键盘按键
               with Listener(on_press=on_press,on_release=on_release) as listener:
                    listener.join()
                    return True
          threading.Thread(target=ak).start()
          if tsm == '最小':
               threading.Thread(target=ak).start()
               threading.Thread(target=ak).start()
               threading.Thread(target=ak).start()
          if tsm == '小':
               threading.Thread(target=ak).start()
               threading.Thread(target=ak).start()
          if tsm == '中':
               threading.Thread(target=ak).start()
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
                              for i in range(1,long):
                                   threading.Thread(target=a).start()
                                   a()
                              return True
     if click == True:
          button_about(0)
          return True


def start(ax,vx,bx,command):
     global txt,txt2,btn,window,t2,free
     free = False
     tkinter.Label(window, text="      时隔  ", font=("Arial Bold", 14)).grid(column=0, row=0, ipady = 15)

     txt = tkinter.ttk.Combobox(window, width = 4, values=(1,10,20,50,100), font=("Arial Bold", 14))
     txt.current(0)
     txt.grid(column=1, row=0)

     tkinter.Label(window, text="毫秒  ", font=("Arial Bold", 14)).grid(column=2, row=0)
     tkinter.Label(window, text="              ", font=("Arial Bold", 14)).grid(column=3, row=0)
     tkinter.Label(window, text=ax, font=("Arial Bold", 14)).grid(column=0, row=1,)

     txt2 = tkinter.ttk.Combobox(window, width = 4, values=(10,20,50,100,200,300,400,500,600,700,800,900,1000,1200,2000,5000), font=('Arial Bold', 14))
     txt2.current(vx)
     txt2.grid(column=1, row=1,)

     tkinter.Label(window, text=bx, font=("Arial Bold", 14)).grid(column=2, row=1,)
          
     btn = tkinter.Button(window, text= "    开始    ", command=command, bg="red")
     btn.grid(column=3, row=1)

def key():
     global txt,txt2,t2
     start(ax = "      长按  ",
           vx = int(0),
           bx = "键     ",
           command = clicked_key)
     
     txt = tkinter.ttk.Combobox(window, width = 4, values=('最小','小','中','大'), font=("Arial Bold", 14))
     txt.current(1)
     txt.grid(column=1, row=0)

     tkinter.Label(window, text="        ", font=("Arial Bold", 14)).grid(column=2, row=0)
     t2 = tkinter.ttk.Combobox(window, width = 4, values=('左键','右键','中键'), font=('Arial Bold', 14))
     t2.current(0)
     t2.grid(column=3, row=0)
     
     txt2 = tkinter.ttk.Combobox(window, width = 4, values=('a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z'), font=('Arial Bold', 14))
     txt2.current(0)
     txt2.grid(column=1, row=1,)

key()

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
     
     tkinter.Label(window, text="      线程  ", font=("Arial Bold", 14)).grid(column=0, row=0, ipady = 10)

     txt = tkinter.ttk.Combobox(window, width = 4, values=(2,3,4,5), font=("Arial Bold", 14))
     txt.current(0)
     txt.grid(column=1, row=0)

     tkinter.Label(window, text="        ", font=("Arial Bold", 14)).grid(column=2, row=0)
     tkinter.Label(window, text="(过大可能卡顿)", font=("宋体", 8), fg="red").grid(column=3, row=0)

#创建子菜单
f1=tkinter.Menu(f,tearoff=False)
f1.add_command(label='次数模式', command = frequency)#子菜单栏
f1.add_command(label='时间模式', command = time)
f1.add_command(label='按键模式', command = key)
f1.add_command(label='线程模式', command = frequency_s)

#创建顶级菜单栏，并关联子菜单
f.add_cascade(label='设置',menu=f1)

window.mainloop()
