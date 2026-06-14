import logging

logging.basicConfig(
    filename="tournament_app.log",
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s"
)

def menu():
    print("""
===== HỆ THỐNG QUẢN LÝ GIẢI ĐẤU RIKKEI ESPOSTS =======
    1. Hiển thị lịch thi đấu & kết quả
    2. Thêm trận đấu mới
    3. cập nhật tỷ số trận đấu
    4. Báo cáo thống kê
    5. Thoát chương trình
=======================================================
""")

def display_matches(match_list):
    """
    Hiển thị lịch thi đấu và kết quả các trận đấu.

    Args:
        match_list (list): Danh sách trận đấu.

    Returns:
        None
    """
    logging.info("User viewed the match list.")

    if not match_list:
        print("Hiện chưa có trận đấu nào trong hệ thống.")
        return

    print("\n--- LỊCH THI ĐẤU & KẾT QUẢ ---")
    print(
        f"{'Mã trận':<10} | "
        f"{'Đội A':<15} | "
        f"{'Đội B':<15} | "
        f"{'Tỷ số':<8} | "
        f"{'Trạng thái'}"
    )
    print("-" * 70)

    for match in match_list:
        try:
            print(
                f"{match['match_id']:<10} | "
                f"{match['team_a']:<15} | "
                f"{match['team_b']:<15} | "
                f"{match['score_a']}-{match['score_b']:<5} | "
                f"{match['status']}"
            )

        except KeyError as error:
            logging.error(f"Missing key in match data: {error}")
            print("Dữ liệu trận đấu không hợp lệ.")

def add_match(match_list):
    """
    Thêm trận đấu mới vào hệ thống.

    Args:
        match_list (list): Danh sách trận đấu.

    Returns:
        None
    """
    print("\n--- THÊM TRẬN ĐẤU MỚI ---")

    match_id = input("Nhập mã trận đấu: ").strip()

    if not match_id:
        print("Mã trận đấu không được để trống.")
        logging.warning(
            "User tried to add a match with empty match ID."
        )
        return

    for match in match_list:
        if match["match_id"] == match_id:
            print(f"Lỗi: Mã trận đấu {match_id} đã tồn tại.")
            logging.warning(
                f"Match ID {match_id} already exists."
            )
            return

    team_a = input("Nhập tên Đội A: ").strip()
    team_b = input("Nhập tên Đội B: ").strip()

    if not team_a or not team_b:
        print("Tên đội không được để trống.")
        logging.warning(
            "User tried to add a match with empty team name."
        )
        return   

def update_score(match_list):
    """
    Cập nhật tỷ số trận đấu.

    Args:
        match_list (list): Danh sách trận đấu.

    Returns:
        None
    """
    print("\n--- CẬP NHẬT TỶ SỐ TRẬN ĐẤU ---")

    match_id = input("Nhập mã trận đấu cần cập nhật: ").strip()

    for match in match_list:
        if match["match_id"] == match_id:

            print(
                f"\nTrận đấu: {match['team_a']} vs "
                f"{match['team_b']} ({match['status']})"
            )

            while True:
                try:
                    score_a = int(
                        input("Nhập điểm Đội A: ").strip()
                    )

                    if score_a < 0:
                        print(
                            "Điểm số phải lớn hơn hoặc bằng 0."
                        )
                        logging.error(
                            f"Negative score input detected: {score_a}"
                        )
                        continue

                    break

                except ValueError as error:
                    print(
                        "Điểm số phải là số nguyên. "
                        "Vui lòng nhập lại."
                    )
                    logging.error(
                        f"Invalid score input. Error: {error}"
                    )

            while True:
                try:
                    score_b = int(
                        input("Nhập điểm Đội B: ").strip()
                    )

                    if score_b < 0:
                        print(
                            "Điểm số phải lớn hơn hoặc bằng 0."
                        )
                        logging.error(
                            f"Negative score input detected: {score_b}"
                        )
                        continue

                    break

                except ValueError as error:
                    print(
                        "Điểm số phải là số nguyên. "
                        "Vui lòng nhập lại."
                    )
                    logging.error(
                        f"Invalid score input. Error: {error}"
                    )

            match["score_a"] = score_a
            match["score_b"] = score_b

            if score_a == 0 and score_b == 0:
                confirm = input(
                    "Tỷ số đang là 0-0. Trọng tài có xác nhận "
                    "trận đã hoàn thành không? (y/n): "
                ).strip().lower()

                if confirm == "y":
                    match["status"] = "Completed"
                else:
                    match["status"] = "Pending"

            else:
                match["status"] = "Completed"

            print(
                f"\nThành công: Đã cập nhật tỷ số trận đấu "
                f"{match_id}."
            )

            logging.info(
                f"Match {match_id} score updated successfully"
            )

            return

    print(f"Không tìm thấy trận đấu mang mã {match_id}.")
    logging.warning(
        f"User tried to update non-existing match {match_id}"
    )
def determine_winner(match):
    """
    Xác định đội thắng của trận đấu.

    Args:
        match (dict): Thông tin trận đấu.

    Returns:
        str: Tên đội thắng, Draw hoặc Not Started.
    """
    if match["status"] == "Pending":
        return "Not Started"

    if match["score_a"] > match["score_b"]:
        return match["team_a"]

    if match["score_b"] > match["score_a"]:
        return match["team_b"]

    return "Draw"

def generate_report(match_list):
    """
    Tạo báo cáo thống kê giải đấu.

    Args:
        match_list (list): Danh sách trận đấu.

    Returns:
        None
    """
    print("\n--- BÁO CÁO THỐNG KÊ GIẢI ĐẤU ---")

    completed_count = 0

    for match in match_list:
        try:
            if match["status"] == "Completed":

                winner = determine_winner(match)

                print(
                    f"{match['match_id']}: "
                    f"{match['team_a']} "
                    f"{match['score_a']}-{match['score_b']} "
                    f"{match['team_b']} | "
                    f"Kết quả: {winner}"
                )

                completed_count += 1

        except KeyError as error:
            logging.error(
                f"Missing key in match data: {error}"
            )

    if completed_count == 0:
        print("Chưa có trận đấu nào hoàn thành.")

    print(
        f"\nTổng số trận đã hoàn thành: "
        f"{completed_count}"
    )

    logging.info(
        "User generated tournament report."
    )
def main ():
    matches = [
        {
            "match_id": "M01",
            "team_a": "T1",
            "team_b": "GenG",
            "score_a": 2,
            "score_b": 1,
            "status": "Completed"
        },
        {
            "match_id": "M02",
            "team_a": "JDG",
            "team_b": "BLG",
            "score_a": 0,
            "score_b": 0,
            "status": "Pending"
        }
    ]
    while True:
        menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        match choice:
            case "1":
                display_matches(matches)
            case "2":
                
                add_match(matches)
            case "3":
                update_score(matches)
            case "4":
                generate_report(matches)
            case "5":
                print("Thoát chương trinh!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")
main()