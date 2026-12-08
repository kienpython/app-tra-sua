import tkinter as tk
import customtkinter as ctk
from ui import chinh_sua_man_hinh_chinh , hien_thi_nen
from models import DoUong
man_hinh_chinh = tk.Tk() 

#TODO: call màn hình chính
chinh_sua_man_hinh_chinh(man_hinh_chinh)

#TODO: call màn hình nền 
hien_thi_nen(man_hinh_chinh)


man_hinh_chinh.mainloop()
