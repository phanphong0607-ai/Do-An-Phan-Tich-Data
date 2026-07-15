from test import to_run_f4

def tinh_du_bao(the_loai_nhap, gia_nhap):
    du_lieu = to_run_f4()
    
    try:
        gia = float(gia_nhap)
        if gia < 0:
            return "Giá bán không được phép là số âm."
    except ValueError:
        return "Giá bán nhập vào phải là một con số hợp lệ."

    if gia == 0:
        return 0.0

    tong_so_huu_all = sum(item.tong_so_ban for item in du_lieu)
    tb_all = tong_so_huu_all / len(du_lieu) if len(du_lieu) > 0 else 1.0

    nhom_re = [item for item in du_lieu if 0 < item.gia < 10]
    tb_re = sum(item.tong_so_ban for item in nhom_re) / len(nhom_re) if len(nhom_re) > 0 else 0
    hs_re = tb_re / tb_all if tb_re > 0 else 1.0

    nhom_vua = [item for item in du_lieu if 10 <= item.gia <= 30]
    tb_vua = sum(item.tong_so_ban for item in nhom_vua) / len(nhom_vua) if len(nhom_vua) > 0 else 0
    hs_vua = tb_vua / tb_all if tb_vua > 0 else 1.0

    nhom_cao = [item for item in du_lieu if 30 < item.gia <= 60]
    tb_cao = sum(item.tong_so_ban for item in nhom_cao) / len(nhom_cao) if len(nhom_cao) > 0 else 0
    hs_cao = tb_cao / tb_all if tb_cao > 0 else 1.0

    nhom_dat = [item for item in du_lieu if item.gia > 60]
    tb_dat = sum(item.tong_so_ban for item in nhom_dat) / len(nhom_dat) if len(nhom_dat) > 0 else 0
    hs_dat = tb_dat / tb_all if tb_dat > 0 else 1.0

    df_loc = [item for item in du_lieu if the_loai_nhap.lower() in item.the_loai.lower()]
    
    if len(df_loc) == 0:
        return f"Không tìm thấy dữ liệu cho thể loại '{the_loai_nhap}'."

    tb_the_loai = sum(item.tong_so_ban for item in df_loc) / len(df_loc)

    if gia < 10:
        he_so = hs_re
    elif 10 <= gia <= 30:
        he_so = hs_vua
    elif 30 < gia <= 60:
        he_so = hs_cao
    else:
        he_so = hs_dat

    nguoi_mua_du_kien = tb_the_loai * he_so
    doanh_thu = nguoi_mua_du_kien * gia

    return round(doanh_thu, 2)