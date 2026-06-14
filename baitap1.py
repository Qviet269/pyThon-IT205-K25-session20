#  PHÂN TÍCH 
# 1. ShowMaker có deaths = 0
#    => (kills + assists) / deaths
#    => chia cho 0
#    => phát sinh ZeroDivisionError.
#
# 2. Chovy có deaths = "ba"
#    => int("ba")
#    => không chuyển được chuỗi sang số nguyên
#    => phát sinh ValueError.
#
# 3. Tên biến cũ: ds, x, n, k, d, a
#    => khó hiểu, không tự mô tả ý nghĩa.
#    => đổi thành:
#       player_stats_list
#       player_stats
#       name
#       kills
#       deaths
#       assists
#
# 4. Tách hàm calculate_kda()
#    => tuân thủ DRY.
#    => dễ tái sử dụng.
#    => dễ bảo trì.
#    => dễ kiểm thử.


# Dữ liệu thống kê
player_stats_list = [
    ("Faker", "10", "2", "8"),
    ("ShowMaker", "15", "0", "10"),
    ("Chovy", "12", "ba", "5")
]


def calculate_kda(kills, deaths, assists):
    return (kills + assists) / deaths


def process_player_stats(player_stats_list):
    print("--- BẢNG XẾP HẠNG KDA ---")

    for player_stats in player_stats_list:
        name, kills, deaths, assists = player_stats

        try:
            kills = int(kills)
            deaths = int(deaths)
            assists = int(assists)

            kda = calculate_kda(kills, deaths, assists)

            print(f"{name}: KDA = {kda:.2f}")

        except ZeroDivisionError:
            print(f"{name}: KDA Hoàn hảo (Perfect Game)!")
            continue

        except ValueError:
            print(f"{name}: Lỗi dữ liệu không hợp lệ!")
            continue


process_player_stats(player_stats_list)