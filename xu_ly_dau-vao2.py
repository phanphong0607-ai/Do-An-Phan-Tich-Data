import pandas as pd
import os

def lam_sach_du_lieu(duong_dan_file_tho, duong_dan_file_sach):
    if not os.path.exists(duong_dan_file_tho):
        print(f"Lỗi: Không tìm thấy file dữ liệu tại '{duong_dan_file_tho}'. Vui lòng kiểm tra lại!")
        return False
        
    try:
        print("Đang đọc file dữ liệu gốc, vui lòng đợi...")
        df = pd.read_csv(duong_dan_file_tho)
        
        df = df.dropna(subset=['Name', 'Price']) 
        
        df = df[df['Price'] >= 0]
        
        if 'Revenue' in df.columns:
            df['Revenue'] = df['Revenue'].fillna(0)
            df = df[df['Revenue'] >= 0] 
            
        df.to_csv(duong_dan_file_sach, index=False)
        print(f"Chúc mừng! Đã lọc xong rác. File sạch được lưu tại: {duong_dan_file_sach}")
        return True
        
    except Exception as e:
        print(f"Hệ thống gặp sự cố khi xử lý dữ liệu: {e}")
        return False

if __name__ == "__main__":
    file_goc = "games.csv"       
    file_sach = "games_clean.csv" 
    
    lam_sach_du_lieu(file_goc, file_sach)