import tkinter as tk
import customtkinter as ctk
from .menu import hien_thi_menu 
from .menu import hien_thi_thanh_toan
def hien_thi_nen(man_hinh_chinh:ctk.CTkFrame):
    man_hinh_nen = ctk.CTkFrame(man_hinh_chinh,fg_color= "#FFFFFF")
    man_hinh_nen.pack(fill = "both",expand = True)
    man_hinh_nen.rowconfigure(0,weight=1,uniform="hang")
    man_hinh_nen.columnconfigure(0,weight=7,uniform="cot")
    man_hinh_nen.columnconfigure(1,weight=3,uniform="cot")
    them_mon = hien_thi_thanh_toan(man_hinh_nen)
    hien_thi_menu(man_hinh_nen, them_mon)