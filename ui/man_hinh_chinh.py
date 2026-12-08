import tkinter as tk
import customtkinter as ctk
def chinh_sua_man_hinh_chinh(man_hinh_chinh:ctk.CTkFrame):
    man_hinh_chinh.title("Quán Trà Sữa Của Vũ")
    chieu_rong_man_hinh = man_hinh_chinh.winfo_screenwidth()
    chieu_cao_man_hinh = man_hinh_chinh.winfo_screenheight()
    man_hinh_chinh.geometry(f"{chieu_rong_man_hinh}x{chieu_cao_man_hinh}+0+0")
    man_hinh_chinh.state("zoomed")
    man_hinh_chinh.minsize(width=chieu_rong_man_hinh,height=chieu_cao_man_hinh)