import tkinter as tk
import customtkinter as ctk
from logic import  get_drinks

def hien_thi_menu(man_hinh_nen:tk.Frame, them_mon):
    man_hinh_menu =tk.Frame(man_hinh_nen,bg="#FFFFFF")
    man_hinh_menu.rowconfigure(0,weight=1,uniform="hang")
    man_hinh_menu.rowconfigure(1,weight=8,uniform="hang")
    man_hinh_menu.rowconfigure(2,weight=1,uniform="hang")
    man_hinh_menu.columnconfigure(0,weight=1,uniform="cot")
    man_hinh_menu.grid(row=0,column=0,sticky="nsew")

    #TODO: chức năng 
    chuc_nang_frame = tk.Frame(man_hinh_menu,bg="#0033FF")
    chuc_nang_frame.grid(row=0,column=0,sticky="nsew")

    #TODO: menu
    danh_muc_san_pham = get_drinks()
    menu_frame = tk.Frame(man_hinh_menu,bg="#FFFFFF")
    for hang in range(3):
        menu_frame.rowconfigure(hang,weight=1,uniform="hang")

    for cot in range(5):
        menu_frame.columnconfigure(cot,weight=1,uniform="cot") 

    menu_frame.grid(row=1,column=0,sticky="nsew")

    
    for index,do_uong in enumerate(danh_muc_san_pham):
        if index<=14:
            nut_do_uong = ctk.CTkButton(
                menu_frame,corner_radius=10,text=do_uong.ten,fg_color="#888888",text_color="#000000", command=lambda mon = do_uong: them_mon(mon)
                )
            if index%5==0:
                nut_do_uong.grid(row=index//5,column=index%5,sticky="nsew",padx=(15,10),pady=10)
            elif index%5==4:
                nut_do_uong.grid(row=index//5,column=index%5,sticky="nsew",padx=(5,15),pady=10)   
            else:
                nut_do_uong.grid(row=index//5,column=index%5,sticky="nsew",padx=(5,10),pady=10)

            # print(nut_do_uong)
    

    #TODO: chân trang
    chan_trang_frame = tk.Frame(man_hinh_menu,bg="#FFFFFF")
    chan_trang_frame.grid(row=2,column=0,sticky="nsew")

    chan_trang_frame.columnconfigure(0,weight=7,uniform="cot")
    chan_trang_frame.columnconfigure(1,weight=3,uniform="cot")
    chan_trang_frame.rowconfigure(0,weight=1,uniform="hang")

    #thông tin thêm 
    thong_tin_them_frame = tk.Frame(chan_trang_frame,bg="#FFFFFF")
    thong_tin_them_frame.columnconfigure(0,weight=4,uniform="cot")
    thong_tin_them_frame.columnconfigure(1,weight=8,uniform="cot")
    thong_tin_them_frame.rowconfigure(0,weight=1,uniform="hang")
    so_dien_thoai_label = tk.Label(thong_tin_them_frame,
    text="☎ hotline: 0354253505",
    font=("arial",12,"bold"),
    bg="#FFFFFF"
    )
    so_dien_thoai_label.grid(column=0,row=0,sticky="w",padx =(15,0))

    phien_ban_label = tk.Label(thong_tin_them_frame,
        text="Phiên bản: 0.0.0.2",
        font=("arial",12,"bold"),
        bg="#FFFFFF"
        )
    phien_ban_label.grid(column=1,row=0,sticky="w")

    thong_tin_them_frame.grid(row=0,column=0,sticky="nsew")


    #đổi trang
    doi_trang_frame = tk.Frame(chan_trang_frame,bg="#FFFFFF")
    doi_trang_frame.columnconfigure(0,weight = 6 ,uniform="cot")
    doi_trang_frame.columnconfigure(1,weight = 2 ,uniform="cot")
    doi_trang_frame.columnconfigure(2,weight = 2 ,uniform="cot")
    doi_trang_frame.rowconfigure(0,weight = 1 ,uniform="hang")
    doi_trang_frame.grid(row=0,column=1,sticky="nsew")



    so_trang = tk.Label(doi_trang_frame,text="1/3",font=("arial",12,"bold"),bg="#FFFFFF")
    so_trang.grid(row=0,column=0,sticky="e")
    trang_truoc=ctk.CTkButton(
        doi_trang_frame,
        corner_radius=1000,text="<",
        fg_color="#888888",
        text_color="#000000",
        width = 30,
        height = 30
        )
    trang_truoc.grid(row=0,column=1,sticky="e")
    trang_sau = ctk.CTkButton(
        doi_trang_frame,
        corner_radius=1000,
        text=">",
        fg_color="#888888",
        text_color="#000000",
        width = 30,
        height= 30
        )
    trang_sau.grid(row=0,column=2,sticky="w")


    
    return man_hinh_menu