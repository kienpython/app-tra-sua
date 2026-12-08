import tkinter as tk
import customtkinter as ctk
from models import DoUong
from .man_hinh_option import (
    mo_man_hinh_option,
    tuy_chon_mac_dinh,
    gia_mot_coc,
    mo_ta_tuy_chon,
    dinh_dang_tien,
)


def tang_giam_so_luong(so_luong: tk.StringVar, buoc:int):
    try:
        hien_tai = int(so_luong.get())
    except ValueError: #ô đang trống hoặc gõ chữ
        hien_tai = 1
    so_luong.set(max(1, hien_tai + buoc)) #không cho xuống dưới 1

def cap_nhat_gia(so_luong: tk.StringVar, gia_san_pham_da_chon_label:tk.Label, mon:DoUong, tuy_chon:dict):
    try:
        sl = int(so_luong.get())
    except ValueError:
        return 0
    gia_san_pham_da_chon_label.configure(text=dinh_dang_tien(gia_mot_coc(mon, tuy_chon)*sl))

def order_item(san_pham_da_chon_frame: tk.Frame, mon:DoUong, hang:int):
    row_order_item = tk.Frame(san_pham_da_chon_frame,bg="#FFFFFF")
    row_order_item.columnconfigure(0,weight=8,uniform="cot")
    row_order_item.columnconfigure(1,weight=6,uniform="cot")
    row_order_item.columnconfigure(2,weight=3,uniform="cot")
    row_order_item.columnconfigure(3,weight=3,uniform="cot")
    row_order_item.grid(row=hang,column=0, sticky="nsew", pady=10)
    # ô số lượng sản phẩm(tạo khung để căn vị trí các button) 
    so_luong_san_pham_frame = tk.Frame(row_order_item,bg="#FFFFFF")
    so_luong_san_pham_frame.columnconfigure(0,weight=1,uniform="cot")
    so_luong_san_pham_frame.rowconfigure(0,weight=1,uniform="hang")
    so_luong_san_pham_frame.grid(row=0,column=1)

    #khung nhập số lượng sản phẩm
    so_luong = tk.StringVar(value=1)
    so_luong_san_pham_entry = ctk.CTkEntry(so_luong_san_pham_frame,
        corner_radius=1000,
        textvariable=so_luong,
        justify = "center",
        width = 200,
        height =40,
        font=("arial",18,"bold"),
        text_color="#000000",
        placeholder_text_color="#000000",
        border_color="#5209B9",
        fg_color = "#FFFFFF",
        bg_color= "#FFFFFF"
        )

    tang_san_pham_button = ctk.CTkButton(
        so_luong_san_pham_frame,
        text="➕",
        width=26,
        height=26,
        fg_color = "#FFFFFF",
        bg_color= "#FFFFFF",
        corner_radius=13,
        font=("arial",10,"bold"),
        text_color="#000000",
        command= lambda:tang_giam_so_luong(so_luong, 1)
        )
    tang_san_pham_button.place(relx=0.9,rely=0.5,anchor="e")

    giam_san_pham_button = ctk.CTkButton(
        so_luong_san_pham_frame,
        text="➖",
        width=26,
        height=26,
        fg_color = "#FFFFFF",
        bg_color= "#FFFFFF",
        corner_radius=13,
        font=("arial",10,"bold"),
        text_color="#000000",
        command= lambda:tang_giam_so_luong(so_luong, -1)
        )
    giam_san_pham_button.place(relx=0.1,rely=0.5,anchor="w")

    so_luong_san_pham_entry.grid(row=0,column=0)

    # giá sản phẩm đã lựa chọn
    gia_san_pham_da_chon_label = ctk.CTkLabel(
        row_order_item,
        text=f"{mon.gia}",
        font=("arial",18,"bold")
        )
    gia_san_pham_da_chon_label.grid(row=0,column=2,sticky="nsew")
    tuy_chon = tuy_chon_mac_dinh()  # mỗi dòng có tuỳ chọn riêng
    so_luong.trace_add("write", lambda *args: cap_nhat_gia(so_luong, gia_san_pham_da_chon_label, mon, tuy_chon))
    cap_nhat_gia(so_luong, gia_san_pham_da_chon_label, mon, tuy_chon)

    def cap_nhat_dong():
        ten = f"{hang+1}.{mon.ten}"
        mo_ta = mo_ta_tuy_chon(tuy_chon)
        if mo_ta:
            ten += f"\n{mo_ta}"
        ten_san_pham_da_chon_label.configure(text=ten)
        cap_nhat_gia(so_luong, gia_san_pham_da_chon_label, mon, tuy_chon)

    #nút  option
    option_button = ctk.CTkButton(
        row_order_item,
        text ="●●●",
        corner_radius=18,
        width=36,
        height=36,
        font=("arial",12,"bold"),
        fg_color="#DDDDDD",
        text_color="#000000",
        command=lambda: mo_man_hinh_option(row_order_item, mon, tuy_chon, cap_nhat_dong)
        )
    option_button.grid(row = 0,column =3)

    #tên sản phẩm 
    ten_san_pham_da_chon_label = ctk.CTkLabel(
        row_order_item,
        text =f"{hang+1}.{mon.ten}",
        font=("arial",18,"bold"),
        justify="left",
        wraplength=220
        )
    ten_san_pham_da_chon_label.grid(row=0,column=0,sticky="w")



    
def hien_thi_thanh_toan (man_hinh_nen:ctk.CTkFrame):

    man_hinh_thanh_toan = ctk.CTkFrame(
        man_hinh_nen ,
        border_width=8 ,
        border_color=("#3016C4"),
        corner_radius=12,
        bg_color="#FFFFFF"
        )
    man_hinh_thanh_toan.rowconfigure(0,weight=1,uniform="hang")
    man_hinh_thanh_toan.rowconfigure(1,weight=7,uniform="hang")
    man_hinh_thanh_toan.rowconfigure(2,weight=1,uniform="hang")
    man_hinh_thanh_toan.rowconfigure(3,weight=1,uniform="hang")
    man_hinh_thanh_toan.columnconfigure(0,weight=1,uniform="cot")
    man_hinh_thanh_toan.grid(row=0,column=1,sticky="nsew")

    #TODO: tìm kiếm sản phẩm
    tim_kiem_san_pham_da_chon_frame = tk.Frame(man_hinh_thanh_toan,bg="#FFFFFF")
    tim_kiem_san_pham_da_chon_frame.grid(row=0,column=0,sticky="nsew",padx = 8,pady = (8,0))
    tim_kiem_san_pham_da_chon_frame.rowconfigure(0,weight=1,uniform="hang")
    tim_kiem_san_pham_da_chon_frame.columnconfigure(0,weight=1,uniform="cot")

    khung_tim_kiem = ctk.CTkEntry(
    tim_kiem_san_pham_da_chon_frame,
    placeholder_text="Tìm đồ uống đã chọn",
    corner_radius=50,
    border_color="#5209B9",
    width = 250,
    height = 50,
    font=("arial",18,"bold"),
    text_color="#000000",
    placeholder_text_color="#000000",
    fg_color = "#FFFFFF",
    bg_color= "#FFFFFF"
    )
    khung_tim_kiem.grid(row=0,column=0,sticky="ew",padx=(0,100))

    #TODO: sản phẩm đã chọn
    san_pham_da_chon_frame = ctk.CTkScrollableFrame(man_hinh_thanh_toan, fg_color="#FFFFFF")
    san_pham_da_chon_frame.grid(row =1 ,column=0,sticky="nsew",padx=8)
    

    san_pham_da_chon_frame.columnconfigure(0,weight=1,uniform="cot")

    
    #TODO: tính tiền
    tinh_tien_frame = tk.Frame(man_hinh_thanh_toan,bg="#FFFFFF")
    tinh_tien_frame.rowconfigure(0,weight=1,uniform="hang")
    tinh_tien_frame.columnconfigure(0,weight=4,uniform="cot")
    tinh_tien_frame.columnconfigure(1,weight=6,uniform="cot")
    tinh_tien_frame.grid(row=2,column=0,sticky="nsew",padx=8)
    #tổng tiền

    #chức năng phụ
    chuc_nang_bo_sung_frame = tk.Frame(tinh_tien_frame,bg="#FFFFFF")
    chuc_nang_bo_sung_frame.rowconfigure(0,weight=1,uniform="hang")
    for cot in range(3):
        chuc_nang_bo_sung_frame.columnconfigure(cot,weight=1,uniform="cot")
    chuc_nang_bo_sung_frame.grid(row=0,column=0,sticky="nsew")
    #hình thức mua
    hinh_thuc_mua_button = ctk.CTkButton(
        chuc_nang_bo_sung_frame,
        text ="🛒",
        fg_color = "#FFFFFF",
        bg_color= "#FFFFFF",
        corner_radius=13,
        font=("arial",30,"bold"),
        text_color="#000000",
        width =30,
        height =30,
        border_color="#5209B9",
        border_width=2
        )
    hinh_thuc_mua_button.grid(row = 0,column=0,sticky="nsew",padx=5)
    #ghi chú
    ghi_chu_button = ctk.CTkButton(
        chuc_nang_bo_sung_frame,
        text ="📖",
        fg_color = "#FFFFFF",
        bg_color= "#FFFFFF",
        corner_radius=13,
        font=("arial",30,"bold"),
        text_color="#000000",
        width =30,
        height =30,
        border_color="#5209B9",
        border_width=2
        )
    ghi_chu_button.grid(row = 0,column=1,sticky="nsew",padx=5)

    #giảm giá
    giam_gia_button = ctk.CTkButton(
        chuc_nang_bo_sung_frame,
        text ="🔖",
        fg_color = "#FFFFFF",
        bg_color= "#FFFFFF",
        corner_radius=13,
        font=("arial",30,"bold"),
        text_color="#000000",
        width =30,
        height =30,
        border_color="#5209B9",
        border_width=2
        )
    giam_gia_button.grid(row = 0,column=2,sticky="nsew",padx=5)

    #khung tổng tiền(1 hàng 4 cột)
    tong_tien_frame = tk.Frame(tinh_tien_frame,bg="#FFFFFF")
    tong_tien_frame.rowconfigure(0,weight=1,uniform="hang")
    tong_tien_frame.columnconfigure(0,weight=5,uniform="cot")
    tong_tien_frame.columnconfigure(1,weight=4,uniform="cot")
    tong_tien_frame.columnconfigure(2,weight=2,uniform="cot")
    tong_tien_frame.columnconfigure(3,weight=4,uniform="cot")
    tong_tien_frame.grid(row=0,column=1,sticky="nsew")

    #label chữ tổng tiền
    tong_tien_label = ctk.CTkLabel(
        tong_tien_frame,
        text ="Tổng tiền",
        font=("arial",18,"bold")
        )
    tong_tien_label.grid(row = 0, column = 1,sticky="nsew")

    #label tổng số cốc 
    tong_so_coc_label = ctk.CTkLabel(
        tong_tien_frame,
        width = 30,
        height =30,
        corner_radius=15,
        border_color="#5209B9",
        border_width=2,
        text ="1",
        font=("arial",18,"bold")
        )
    tong_so_coc_label.grid(row = 0, column = 2)

    #label tổng số tiền 
    tong_so_tien_label = ctk.CTkLabel(
        tong_tien_frame,
        text ="35.000",
        font=("arial",18,"bold")
        )
    tong_so_tien_label.grid(row = 0,column=3,sticky="nsew")
    #TODO: thanh_toan(1 hàng ,2 cột)
    thanh_toan_frame = tk.Frame(man_hinh_thanh_toan,bg="#FFFFFF")
    thanh_toan_frame.grid(row=3,column=0,sticky="nsew",padx=8,pady=(0,8))
    thanh_toan_frame.rowconfigure(0,weight=1,uniform="hang")
    thanh_toan_frame.columnconfigure(0,weight=3,uniform="cot")
    thanh_toan_frame.columnconfigure(1,weight=7,uniform="cot")

    #Tạm tính:
    tam_tinh_button =ctk.CTkButton(
        thanh_toan_frame,
        fg_color="#FFFFFF",
        text="🧾 Tạm tính",
        font=("arial",18,"bold"),
        border_color="#5209B9",
        border_width=4,
        text_color="#0000FF",
        corner_radius=100
        )
    tam_tinh_button.grid(row =0 ,column =0,sticky="nsew",padx=5)

    #Thành toan:
    thanh_toan_button =ctk.CTkButton(
        thanh_toan_frame,
        text="Thanh toán",
        font=("arial",18,"bold"),
        border_color="#0000FF",
        border_width=4,
        text_color="#FFFFFF",
        fg_color="#0000FF",
        corner_radius=100
    )
    thanh_toan_button.grid(row =0 ,column =1,sticky="nsew",padx=5)


    danh_sach_mon = []
    def them_mon(mon:DoUong):
        order_item(san_pham_da_chon_frame, mon, len(danh_sach_mon))
        danh_sach_mon.append(mon)
    return them_mon