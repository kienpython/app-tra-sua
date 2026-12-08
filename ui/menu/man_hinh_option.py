import customtkinter as ctk
from models import DoUong
from models.topping import Topping

MUC_DUONG = ["Không đường", "Ít đường", "Bình thường"]
MUC_DA = ["Không đá", "Ít đá", "Bình thường"]

# tạm để trong code, sau này có thể lấy từ database
DANH_SACH_TOPPING = [
    Topping("Trân châu đen", 5000),
    Topping("Trân châu trắng", 7000),
    Topping("Thạch dừa", 5000),
    Topping("Pudding trứng", 8000),
    Topping("Kem cheese", 10000),
]


def dinh_dang_tien(so_tien: int):
    return f"{so_tien:,}".replace(",", ".")


def tuy_chon_mac_dinh():
    return {"duong": "Bình thường", "da": "Bình thường", "topping": []}


def gia_mot_coc(mon: DoUong, tuy_chon: dict):
    return mon.gia + sum(topping.gia for topping in tuy_chon["topping"])


def mo_ta_tuy_chon(tuy_chon: dict):
    mo_ta = []
    if tuy_chon["duong"] != "Bình thường":
        mo_ta.append(tuy_chon["duong"])
    if tuy_chon["da"] != "Bình thường":
        mo_ta.append(tuy_chon["da"])
    for topping in tuy_chon["topping"]:
        mo_ta.append(f"+ {topping.ten}")
    return ", ".join(mo_ta)


def mo_man_hinh_option(man_hinh_cha, mon: DoUong, tuy_chon: dict, khi_xac_nhan):
    popup = ctk.CTkToplevel(man_hinh_cha, fg_color="#FFFFFF")
    popup.title("Tuỳ chọn đồ uống")
    popup.resizable(False, False)
    popup.transient(man_hinh_cha.winfo_toplevel())

    # thông tin sản phẩm
    ctk.CTkLabel(
        popup,
        text=f"{mon.ten} (size {mon.size})",
        font=("arial", 20, "bold"),
        text_color="#000000",
    ).pack(padx=30, pady=(20, 0))
    ctk.CTkLabel(
        popup,
        text=f"Giá: {dinh_dang_tien(mon.gia)}",
        font=("arial", 16),
        text_color="#000000",
    ).pack(padx=30)

    def tieu_de(chu):
        ctk.CTkLabel(
            popup, text=chu, font=("arial", 16, "bold"), text_color="#000000"
        ).pack(anchor="w", padx=30, pady=(15, 5))

    # đường, đá: chỉ chọn được 1 mức
    tieu_de("Đường")
    duong = ctk.StringVar(value=tuy_chon["duong"])
    ctk.CTkSegmentedButton(popup, values=MUC_DUONG, variable=duong).pack(fill="x", padx=30)

    tieu_de("Đá")
    da = ctk.StringVar(value=tuy_chon["da"])
    ctk.CTkSegmentedButton(popup, values=MUC_DA, variable=da).pack(fill="x", padx=30)

    # topping: chọn được nhiều loại
    tieu_de("Topping")
    ten_da_chon = [topping.ten for topping in tuy_chon["topping"]]
    lua_chon_topping = []

    def topping_da_chon():
        return [topping for topping, bien in lua_chon_topping if bien.get()]

    def cap_nhat_gia_popup():
        gia = gia_mot_coc(mon, {"topping": topping_da_chon()})
        gia_label.configure(text=f"Giá 1 cốc: {dinh_dang_tien(gia)}")

    for topping in DANH_SACH_TOPPING:
        bien = ctk.BooleanVar(value=topping.ten in ten_da_chon)
        lua_chon_topping.append((topping, bien))
        ctk.CTkCheckBox(
            popup,
            text=f"{topping.ten} (+{dinh_dang_tien(topping.gia)})",
            variable=bien,
            command=cap_nhat_gia_popup,
            text_color="#000000",
        ).pack(anchor="w", padx=30, pady=3)

    gia_label = ctk.CTkLabel(popup, font=("arial", 18, "bold"), text_color="#0000FF")
    gia_label.pack(pady=(15, 5))
    cap_nhat_gia_popup()

    def xac_nhan():
        tuy_chon["duong"] = duong.get()
        tuy_chon["da"] = da.get()
        tuy_chon["topping"] = topping_da_chon()
        popup.destroy()
        khi_xac_nhan()

    nut_frame = ctk.CTkFrame(popup, fg_color="#FFFFFF")
    nut_frame.pack(fill="x", padx=30, pady=(5, 20))
    ctk.CTkButton(
        nut_frame,
        text="Huỷ",
        command=popup.destroy,
        fg_color="#DDDDDD",
        text_color="#000000",
    ).pack(side="left", expand=True, padx=5)
    ctk.CTkButton(
        nut_frame, text="Xác nhận", command=xac_nhan, fg_color="#0000FF"
    ).pack(side="left", expand=True, padx=5)

    # đợi cửa sổ hiện ra rồi mới khoá màn hình chính
    popup.after(100, lambda: (popup.lift(), popup.focus(), popup.grab_set()))
    return popup
