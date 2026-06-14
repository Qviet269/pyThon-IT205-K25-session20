"""
PHÂN TÍCH THIẾT KẾ

1. Clean Code áp dụng:
- Đặt tên biến, hàm theo chuẩn snake_case.
- Mỗi hàm chỉ thực hiện một nhiệm vụ.
- Viết docstring cho tất cả hàm.

2. Logging:
- File log: roster_app.log
- Format:
[Thời gian] - [Level] - [Message]

3. update_player_status()

Input:
- roster_list
- player_id
- lựa chọn cập nhật
- lương mới hoặc trạng thái mới

Output:
- Cập nhật dữ liệu tuyển thủ

Exceptions:
- ValueError: nhập sai lương
- KeyError: dữ liệu bị thiếu

Pseudocode:
- Nhập mã tuyển thủ
- Tìm tuyển thủ
- Nếu không tồn tại -> báo lỗi
- Hiển thị thông tin
- Chọn cập nhật lương hoặc trạng thái
- Thực hiện cập nhật
- Ghi log
"""

import logging

logging.basicConfig(
    filename="roster_app.log",
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s"
)


def calculate_actual_pay(player):
    """
    Tính lương thực nhận.
    Active = 100%
    Benched = 50%
    """
    if player["status"] == "Benched":
        return player["salary"] * 0.5

    return player["salary"]


def display_roster(roster_list):
    """
    Hiển thị đội hình hiện tại.
    """
    logging.info("Coach viewed the team roster.")

    if not roster_list:
        print("Đội hình hiện đang trống.")
        return

    print("\n--- ĐỘI HÌNH RIKKEI ESPORTS ---")

    print(
        f"{'ID':<8} | "
        f"{'Tên tuyển thủ':<20} | "
        f"{'Vị trí':<15} | "
        f"{'Lương':<12} | "
        f"{'Trạng thái'}"
    )

    print("-" * 85)

    for player in roster_list:
        try:
            status = player.get("status", "Unknown")

            player_name = player["name"]

            if status == "Benched":
                player_name += " [DỰ BỊ]"

            print(
                f"{player['player_id']:<8} | "
                f"{player_name:<20} | "
                f"{player['role']:<15} | "
                f"{player['salary']:<12,.1f} | "
                f"{status}"
            )

        except KeyError:
            print("Lỗi dữ liệu tuyển thủ.")


def sign_player(roster_list):
    """
    Chiêu mộ tuyển thủ mới.
    """
    print("\n--- CHIÊU MỘ TUYỂN THỦ MỚI ---")

    player_id = input(
        "Nhập mã tuyển thủ: "
    ).strip().upper()

    for player in roster_list:
        if player["player_id"] == player_id:
            print(
                f"Lỗi: Mã tuyển thủ "
                f"{player_id} đã tồn tại."
            )

            logging.warning(
                f"Failed to sign player - "
                f"Duplicate player ID {player_id}"
            )
            return

    player_name = input(
        "Nhập tên tuyển thủ: "
    ).strip().title()

    role = input(
        "Nhập vị trí thi đấu: "
    ).strip().title()

    while True:
        try:
            salary = float(
                input(
                    "Nhập mức lương hàng tháng: "
                )
            )

            if salary <= 0:
                print(
                    "Lương phải là số dương. "
                    "Vui lòng nhập lại."
                )
                continue

            break

        except ValueError:
            print(
                "Lương phải là số. "
                "Vui lòng nhập lại."
            )

            logging.warning(
                "Failed to sign player - "
                "Invalid salary input"
            )

    roster_list.append(
        {
            "player_id": player_id,
            "name": player_name,
            "role": role,
            "salary": salary,
            "status": "Active"
        }
    )

    print(
        f"Thành công: Đã chiêu mộ "
        f"tuyển thủ {player_name}."
    )

    logging.info(
        f"Signed new player "
        f"{player_name} with salary {salary}"
    )


def update_player_status(roster_list):
    """
    Cập nhật lương hoặc trạng thái.
    """
    print(
        "\n--- CẬP NHẬT LƯƠNG & "
        "TRẠNG THÁI THI ĐẤU ---"
    )

    player_id = input(
        "Nhập mã tuyển thủ cần cập nhật: "
    ).strip().upper()

    for player in roster_list:

        if player["player_id"] == player_id:

            print(f"\nTuyển thủ: {player['name']}")
            print(f"Vị trí: {player['role']}")
            print(
                f"Lương hiện tại: "
                f"{player['salary']:,.1f}"
            )
            print(
                f"Trạng thái hiện tại: "
                f"{player['status']}"
            )

            print("""
1. Cập nhật lương
2. Cập nhật trạng thái thi đấu
""")

            choice = input(
                "Chọn chức năng cập nhật (1-2): "
            ).strip()

            if choice == "1":

                while True:
                    try:
                        new_salary = float(
                            input(
                                "Nhập mức lương mới: "
                            )
                        )

                        if new_salary <= 0:
                            print(
                                "Lương phải là số dương."
                            )
                            continue

                        old_salary = player["salary"]

                        player["salary"] = new_salary

                        print(
                            f"Thành công: Đã cập nhật "
                            f"lương cho tuyển thủ "
                            f"{player_id}."
                        )

                        logging.info(
                            f"Updated player "
                            f"{player_id} salary "
                            f"from {old_salary} "
                            f"to {new_salary}"
                        )

                        return

                    except ValueError:
                        print(
                            "Lương phải là số."
                        )

            elif choice == "2":

                print("""
1. Active
2. Benched
""")

                status_choice = input(
                    "Nhập lựa chọn trạng thái (1-2): "
                ).strip()

                if status_choice == "1":
                    player["status"] = "Active"

                elif status_choice == "2":
                    player["status"] = "Benched"

                else:
                    print(
                        "Lựa chọn không hợp lệ."
                    )
                    return

                print(
                    f"Thành công: Đã cập nhật "
                    f"trạng thái cho tuyển thủ "
                    f"{player_id}."
                )

                logging.info(
                    f"Updated player "
                    f"{player_id} status to "
                    f"{player['status']}"
                )

                return

            return

    print(
        f"Không tìm thấy tuyển thủ "
        f"mang mã {player_id}."
    )

    logging.warning(
        f"Failed to update player - "
        f"Player ID {player_id} not found"
    )


def generate_payroll_report(roster_list):
    """
    Báo cáo quỹ lương hàng tháng.
    """
    print(
        "\n--- BÁO CÁO QUỸ LƯƠNG "
        "HÀNG THÁNG ---"
    )

    if not roster_list:
        print(
            "Đội hình hiện đang trống. "
            "Tổng quỹ lương: 0.0"
        )
        return

    total_payroll = 0

    print(
        f"{'ID':<8} | "
        f"{'Tên tuyển thủ':<15} | "
        f"{'Trạng thái':<10} | "
        f"{'Lương gốc':<12} | "
        f"{'Lương thực nhận'}"
    )

    print("-" * 90)

    try:

        for player in roster_list:

            actual_pay = calculate_actual_pay(
                player
            )

            total_payroll += actual_pay

            print(
                f"{player['player_id']:<8} | "
                f"{player['name']:<15} | "
                f"{player['status']:<10} | "
                f"{player['salary']:<12,.1f} | "
                f"{actual_pay:,.1f}"
            )

    except KeyError as error:

        print(
            "Lỗi: Một tuyển thủ đang "
            "bị thiếu dữ liệu."
        )

        logging.error(
            f"Missing key while generating "
            f"payroll report: {error}"
        )

        total_payroll = 0

    print("-" * 90)

    print(
        f"Tổng quỹ lương hàng tháng: "
        f"{total_payroll:,.1f}"
    )

    logging.info(
        f"Generated monthly payroll "
        f"report. Total: {total_payroll}"
    )


def menu():
    """
    Hiển thị menu.
    """
    print("""
===== HỆ THỐNG QUẢN LÝ ĐỘI HÌNH RIKKEI ESPORTS =====
1. Xem đội hình thi đấu hiện tại
2. Chiêu mộ tuyển thủ mới
3. Cập nhật lương & Trạng thái thi đấu
4. Báo cáo quỹ lương hàng tháng
5. Thoát hệ thống
====================================================
""")


def main():
    """
    Hàm chính.
    """
    roster = [
        {
            "player_id": "P01",
            "name": "Faker",
            "role": "Mid Lane",
            "salary": 5000.0,
            "status": "Active"
        },
        {
            "player_id": "P02",
            "name": "Oner",
            "role": "Jungle",
            "salary": 3500.0,
            "status": "Active"
        },
        {
            "player_id": "P03",
            "name": "Ruler",
            "role": "ADC",
            "salary": 6000.0,
            "status": "Benched"
        }
    ]

    while True:

        menu()

        choice = input(
            "Chọn chức năng (1-5): "
        ).strip()

        match choice:

            case "1":
                display_roster(roster)

            case "2":
                sign_player(roster)

            case "3":
                update_player_status(roster)

            case "4":
                generate_payroll_report(roster)

            case "5":
                logging.info(
                    "Roster management system closed."
                )

                print("Thoát hệ thống.")
                break

            case _:
                print("Lựa chọn không hợp lệ.")

                logging.warning(
                    "Invalid menu choice selected"
                )


main()