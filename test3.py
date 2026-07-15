import matplotlib.pyplot as plt
from test  import xu_ly_file
def bieu_do ():
    fig,ax = plt.subplots(figsize=(6,4) ,dpi= 100)
    data = xu_ly_file ()
    ten_the_loai = [item.the_loai for item in data]
    doanh_thu_trung_binh = [item.danh_thu_trung_binh for item in data]
    tong_so_ban = [item.tong_so_ban for item in data]
    ax.bar(ten_the_loai, doanh_thu_trung_binh)
    ax.set_title("Doanh thu trung bình theo thể loại")
    ax.set_xlabel("Thể loại")
    ax.set_ylabel("Doanh thu trung bình")
    ax.tick_params(axis='x', rotation = 90 )
    ax.ticklabel_format(style='plain',axis='y')

    return fig 
def bieu_do2 ():
    fig,ax = plt.subplots(figsize=(6,4) ,dpi= 100)
    data = xu_ly_file ()
    ten_the_loai = [item.the_loai for item in data]
    doanh_thu_trung_binh = [item.danh_thu_trung_binh for item in data]
    tong_so_ban = [item.tong_so_ban for item in data]
    ax.bar(ten_the_loai, tong_so_ban)
    ax.set_title('tổng số bản bán đc ')
    ax.set_xlabel('thể loại ')
    ax.set_ylabel('số lượng ng chơi đã mua game ')
    ax.tick_params(axis='x', rotation = 90 )
    ax.ticklabel_format(style='plain',axis='y')
    
    return fig 
# Chạy thử nghiệm và hiển thị biểu đồ
if __name__ == "__main__":
    # Gọi hàm vẽ và hiển thị biểu đồ 1 (Doanh thu TB)
    fig1 = bieu_do()
    plt.show()
    
    # Gọi hàm vẽ và hiển thị biểu đồ 2 (Tổng số bản bán)
    fig2 = bieu_do2()
    plt.show()