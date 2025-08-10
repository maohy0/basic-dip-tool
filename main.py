# 这里写用户交互界面
# Generated on: Jul 1, 2025
# Author: Mao Hongyu

import tkinter as tk
from tkinter import filedialog  # 要注意，filedialog是tkinter下属的模块，所以要单独import，跟torch.nn一样
from ip import *
from PIL import Image, ImageTk

def upload_image():
    global file
    # 注意路径中不要有中文，否则OpenCV读不到图像
    file = filedialog.askopenfilename(
        title="选择图片",
        filetypes=[('Picture Files', ('*.jpg', '*.jpeg', '*.png', '*.gif', '*.tif', '*.tiff')), ('All Files', '*.*')]
    )
    if file.strip() != '':
        f.set(file)
        tkshow(file)    # 同时显示图片

def tkshow(file: str) -> None:
    # for w in img_frame.winfo_children():
    #     w.destroy()

    try:
        original_img = Image.open(file).convert("L")
        original_img.thumbnail((500, 500))  # 调整大小，限制最大为500x500
        global tkimg
        tkimg = ImageTk.PhotoImage(original_img)
        tk.Label(oimg_frame, image=tkimg).grid(row=0, column=1, padx=5)
    except Exception as e:
        print(e)

# 这里封装的函数都是为了tk的按钮调用，都没有输入和返回值，通过调用全局变量file运作
def tkblur():
    blur(file)
    processed_img = Image.open('blur.jpg')
    processed_img.thumbnail((500, 500))
    global tkpimg
    tkpimg = ImageTk.PhotoImage(processed_img)
    tk.Label(pimg_frame, image=tkpimg).grid(row=0, column=1, padx=5)

def tkadd_noise():
    add_noise(file)
    processed_img = Image.open('add_noise.jpg')
    processed_img.thumbnail((500, 500))
    global tkpimg
    tkpimg = ImageTk.PhotoImage(processed_img)
    tk.Label(pimg_frame, image=tkpimg).grid(row=0, column=1, padx=5)

def tkremove_noise():
    remove_noise(file)
    processed_img = Image.open('remove_noise.jpg')
    processed_img.thumbnail((500, 500))
    global tkpimg
    tkpimg = ImageTk.PhotoImage(processed_img)
    tk.Label(pimg_frame, image=tkpimg).grid(row=0, column=1, padx=5)

def tksharpen():
    sharpen(file)
    processed_img = Image.open('sharpen.jpg')
    processed_img.thumbnail((500, 500))
    global tkpimg
    tkpimg = ImageTk.PhotoImage(processed_img)
    tk.Label(pimg_frame, image=tkpimg).grid(row=0, column=1, padx=5)

def tkfrequency():
    frequency(file)
    processed_img = Image.open('frequency.jpg')
    processed_img.thumbnail((500, 500))
    global tkpimg
    tkpimg = ImageTk.PhotoImage(processed_img)
    tk.Label(pimg_frame, image=tkpimg).grid(row=0, column=1, padx=5)

def tkbinary():
    binary(file)
    processed_img = Image.open('binary.jpg')
    processed_img.thumbnail((500, 500))
    global tkpimg
    tkpimg = ImageTk.PhotoImage(processed_img)
    tk.Label(pimg_frame, image=tkpimg).grid(row=0, column=1, padx=5)

def tkreverse():
    reverse(file)
    processed_img = Image.open('reverse.jpg')
    processed_img.thumbnail((500, 500))
    global tkpimg
    tkpimg = ImageTk.PhotoImage(processed_img)
    tk.Label(pimg_frame, image=tkpimg).grid(row=0, column=1, padx=5)

root = tk.Tk()
root.title("图像处理软件")

f = tk.StringVar()  # 文件名存储进变量，后面会用

upload_frame = tk.Frame(root)
upload_frame.grid(row=0, padx=5, pady=5)
tk.Label(upload_frame, text="选择图片").grid(row=0, column=0, padx=5)
tk.Entry(upload_frame, textvariable=f).grid(row=0, column=1, padx=15)
tk.Button(upload_frame, text="打开图片", command=upload_image).grid(row=0, column=2, padx=5)

oimg_frame = tk.Frame(root)
oimg_frame.grid(row=1, column=0, padx=5, pady=5)
tk.Label(oimg_frame, text="处理前的图片").grid(row=0, column=0, padx=5)

pimg_frame = tk.Frame(root)
pimg_frame.grid(row=1, column=1, padx=5, pady=5)
tk.Label(pimg_frame, text="处理后的图片").grid(row=0, column=0, padx=5)

process_frame = tk.Frame(root)
process_frame.grid(row=2, padx=5, pady=5)
tk.Label(process_frame, text="选择功能").grid(row=0, column=0, padx=5)
tk.Button(process_frame, text="模糊图像", command=tkblur).grid(row=0, column=1, padx=5)
tk.Button(process_frame, text="增加噪声", command=tkadd_noise).grid(row=0, column=2, padx=5)
tk.Button(process_frame, text="去除噪声", command=tkremove_noise).grid(row=0, column=3, padx=5)
tk.Button(process_frame, text="边缘检测", command=tksharpen).grid(row=0, column=4, padx=5)
tk.Button(process_frame, text="频域分析", command=tkfrequency).grid(row=0, column=5, padx=5)
tk.Button(process_frame, text="二值图像", command=tkbinary).grid(row=0, column=6, padx=5)
tk.Button(process_frame, text="负片图像", command=tkreverse).grid(row=0, column=7, padx=5)

root.mainloop()