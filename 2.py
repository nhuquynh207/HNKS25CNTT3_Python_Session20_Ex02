
# BÀI TẬP: LỖI HỆ THỐNG TÍNH ĐIỂM THƯỞNG CUỐI MÙA (END-OF-SEASON BONUS)
# (1) PHÂN TÍCH LỖI (CODE REVIEW):
# - Q1: "SofM" bị IndexError vì Tuple chỉ có 2 phần tử, truy cập p[2] (phần tử thứ 3) không tồn tại.
#       "Levi" có đủ 3 phần tử (Tên, Số trận, MMR) nên chạy bình thường.
# - Q2: "Optimus" sẽ sập ở dòng ép kiểu: `int(r)`. Báo lỗi `ValueError` vì "N/A" là chữ, không thể đổi thành số.
# - Q3: Thêm `print("Đang xử lý:", p)` giúp cô lập dữ liệu lỗi, biết chính xác bản ghi nào làm sập app khi crash.
# - Q4: Tên biến cũ (ds, p, t, m, r, b) quá tối nghĩa, vi phạm quy tắc Clean Code, khó bảo trì.


# Dữ liệu giả lập từ API
player_records = [
    ("Levi", 120, 2500),      # Dữ liệu chuẩn
    ("SofM", 150),            # Lỗi API: Thiếu MMR (IndexError)
    ("Optimus", 100, "N/A"),  # Lỗi dữ liệu: MMR là chữ (ValueError)
    ("Paladin", 110, 2600)    # Dữ liệu chuẩn phía sau
]

def calculate_bonus(matches, mmr):
    return (matches * 10) + (int(mmr) * 0.5)

def process_bonus_system(records):
    print("--- BẢNG TÍNH THƯỞNG RP ---")
    
    for record in records:
        name = record[0]
        
        try:
            matches = record[1]
            mmr = record[2] 
            
            bonus = calculate_bonus(matches, mmr)
            print(f"Tuyển thủ {name} nhận được {bonus} RP")
            
        except IndexError:
            print(f"[{name}]: Lỗi - Hồ sơ bị thiếu thông tin!")
            continue 
            
        except ValueError:
            print(f"[{name}]: Lỗi - Dữ liệu MMR không hợp lệ!")
            continue

