from collections import namedtuple
import pandas as pd
GameDetail = namedtuple("GameDetail", ["the_loai", "gia", "tong_so_ban"])
GameResult = namedtuple("GameResult", ["the_loai", "danh_thu_trung_binh", "tong_so_ban"])
maxresult = namedtuple ("maxresult",["the_loai","doanh_thu" ])
danh_sach_chuan = {
    "Action", "RPG", "Strategy", "Adventure", "Simulation",
    "Sports", "Racing", "Casual", "Indie", "Massively Multiplayer",
    "Survival","Open World", "Shooter", "Puzzle", "Platformer",
    "Horror", "Rogue-like", "Fantasy", "Sci-fi", "Story Rich",
    "Anime", "Visual Novel", "Dark Fantasy", "Cyberpunk",
}

def xu_ly_file (file="games_clean.csv"):
    du_lieu = pd.read_csv(file)

    du_lieu["Estimated owners"] = (
        du_lieu["Estimated owners"]
        .astype(str)
        .str.split("-")
        .str[0]
        .str.replace(",", "")
        .str.strip()
        .astype(int)
    )

    du_lieu["DoanhThu"] = du_lieu["Price"] * du_lieu["Estimated owners"]

    cot_the_loai = du_lieu["Tags"].dropna()
    cac_the_loai = set()
    for dong in cot_the_loai:
        danh_sach = dong.split(",")
        for the_loai in danh_sach:
            ten_tag = the_loai.strip()
            if ten_tag in danh_sach_chuan:
                cac_the_loai.add(ten_tag)

    f2kq = []

    for the_loai in sorted(cac_the_loai):
        nhom = du_lieu[du_lieu["Tags"].str.contains(the_loai, na=False)]
        doanh_thu_tb = round(nhom["DoanhThu"].mean(), 2) if not nhom.empty else 0
        tong_ban = int(nhom["Estimated owners"].sum())
        f2kq.append(GameResult(the_loai, doanh_thu_tb, tong_ban))

    return f2kq

#test 
if __name__ == "__main__":
    data_gui = xu_ly_file()

    for item in data_gui:
        print(
            f"Thể loại: {item.the_loai} | Doanh thu TB: {item.danh_thu_trung_binh} | Tổng bán: {item.tong_so_ban}"
        )
def max_dttb ():
    
    data = xu_ly_file()
    if data:
        tlmax = max(data, key=lambda x: x.danh_thu_trung_binh)
        return maxresult(*tlmax[:2])

def to_run_f4 (file="games_clean.csv"):
    du_lieu = pd.read_csv(file)

    du_lieu["Estimated owners"] = (
        du_lieu["Estimated owners"]
        .astype(str)
        .str.split("-")
        .str[0]
        .str.replace(",", "")
        .str.strip()
        .astype(int)
    )

    cot_the_loai = du_lieu["Tags"].dropna()
    cac_the_loai = set()
    for dong in cot_the_loai:
        danh_sach = dong.split(",")
        for the_loai in danh_sach:
            ten_tag = the_loai.strip()
            if ten_tag in danh_sach_chuan:
                cac_the_loai.add(ten_tag)

    f4_data = []

    for the_loai in sorted(cac_the_loai):
        nhom = du_lieu[du_lieu["Tags"].str.contains(the_loai, na=False)]
        for _, row in nhom.iterrows():
            gia_game = float(row["Price"]) if pd.notna(row["Price"]) else 0.0
            so_ban = int(row["Estimated owners"])
            f4_data.append(GameDetail(the_loai, gia_game, so_ban))

    return f4_data