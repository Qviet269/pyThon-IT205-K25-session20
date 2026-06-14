# ================= PHÂN TÍCH NGẮN GỌN =================
# 1. Lỗi IndexError: tuple index out of range
#    - Levi có đủ 3 phần tử:
#      ("Levi", 120, 2500)
#      nên p[2] tồn tại => chạy bình thường.
#
#    - SofM chỉ có:
#      ("SofM", 150)
#      chỉ có index 0 và 1.
#
#      p[2] không tồn tại nên phát sinh:
#      IndexError: tuple index out of range
#
# 2. Nếu sửa SofM thành:
#      ("SofM", 150, 2800)
#
#    Khi đến Optimus:
#      ("Optimus", 100, "N/A")
#
#    Dòng:
#      int(mmr)
#
#    trở thành:
#      int("N/A")
#
#    => phát sinh:
#      ValueError
#
# 3. Debug bằng:
#      print("Đang xử lý:", record)
#
#    Giúp xác định chương trình đang xử lý bản ghi nào
#    ngay trước khi bị crash.
#
# 4. Đổi tên biến theo Clean Code:
#
#    ds -> player_records
#    p  -> record
#    t  -> name
#    m  -> matches
#    r  -> mmr
#    b  -> bonus
#
# 5. Tách hàm calculate_bonus()
#    => tái sử dụng
#    => dễ bảo trì
#    => dễ kiểm thử
#    => tuân thủ DRY


# Dữ liệu từ API
player_records = [
    ("Levi", 120, 2500),
    ("SofM", 150),
    ("Optimus", 100, "N/A")
]


def calculate_bonus(matches, mmr):
    return (matches * 10) + (mmr * 0.5)


def process_bonus(player_records):
    print("--- BẢNG TÍNH THƯỞNG RP ---")

    for record in player_records:

        # Debug
        print("Đang xử lý:", record)

        name = record[0]

        try:
            matches = record[1]
            mmr = int(record[2])

            bonus = calculate_bonus(matches, mmr)

            print(f"{name}: Nhận được {bonus} RP")

        except IndexError:
            print(f"{name}: Lỗi - Hồ sơ bị thiếu thông tin!")
            continue

        except ValueError:
            print(f"{name}: Lỗi - Dữ liệu MMR không hợp lệ!")
            continue


process_bonus(player_records)