# 1. Tái cấu trúc (DRY & PEP 8)
# - Hàm dùng chung: Tạo hàm 'find_match' thay thế hoàn toàn cho cả 'any' và 'next' ở các hàm khác.
# - Đặt tên: Tuân thủ snake_case (match_list, match_id).
# - Bẫy lỗi: Dùng try-except ValueError xử lý việc gõ chữ hoặc nhập số âm khi nhập tỷ số.

# 2. Ghi nhật ký (Logging)
# - File lưu: tournament_app.log (Nằm cùng folder bằng Path(__file__).parent).
# - Format: [%(asctime)s] - [%(levelname)s] - %(message)s

from pathlib import Path
import logging

matches = [
    {
        "match_id": "M01",
        "team_a": "T1",
        "team_b": "GenG",
        "score_a": 2,
        "score_b": 1,
        "status": "Completed",
    },
    {
        "match_id": "M02",
        "team_a": "JDG",
        "team_b": "BLG",
        "score_a": 0,
        "score_b": 0,
        "status": "Pending",
    },
]

file_log_path = Path(__file__).parent / "tournament_app.log"

logging.basicConfig(
    filename=file_log_path,
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - [%(message)s]",
    datefmt="%Y-%m-%d %H:%M:%S",
    encoding="utf-8",
)


def find_match(match_id: str, match_list: list):
    return next((m for m in match_list if match_id == m.get("match_id")), None)


def string_input(str_name: str):
    while True:
        string = input(f"Nhập {str_name}: ").strip()

        if not string:
            print(f"{str_name.capitalize()} không được để trống")
            logging.warning(f"Empty input: {str_name}")
            continue

        return string


def int_input(int_name: str):
    while True:
        try:
            score = int(input(f"Nhập điểm của {int_name}: "))

            if score < 0:
                print("Điểm số phải lớn hơn hoặc bằng 0")
                logging.error(f"Negative score input detected: {int_name}")
                continue

            return score

        except ValueError as e:
            print("Điểm số phải là số nguyên. Vui lòng nhập lại.")
            logging.error(f"Invalid score input. Error: {e}")


def determine_winner(match: dict):
    if match.get("status") == "Pending":
        return "Not Started"

    try:
        score_a = match["score_a"]
        score_b = match["score_b"]
    except KeyError:
        raise ValueError("Data Error")

    if score_a > score_b:
        return match.get("team_a", "Unknown")
    elif score_b > score_a:
        return match.get("team_b", "Unknown")
    return "Draw"


def display_matches(match_list: list):
    print("\n--- LỊCH THI ĐẤU VÀ KẾT QUẢ ---")
    if not match_list:
        print("Hiện chưa có danh sách nào trong hệ thống")
        return

    print(f"{'Mã trận':<9} | {'Đội A':<15} | {'Đội B':<15} | {'Tỷ số':<7} | Trạng thái")
    print("-" * 70)
    for m in match_list:
        try:
            print(
                f"{m['match_id']:<9} | {m['team_a']:<15} | {m['team_b']:<15} | {m['score_a']}-{m['score_b']} | {m['status']}"
            )
        except KeyError as e:
            logging.error(f"Missing key while displaying match_list: {e}")
            print(f"{m.get('match_id', 'N/A'):<9} | Lỗi dữ liệu trận đấu.")

    logging.info("User viewed the match list.")


def add_match(match_list: list):
    print("\n--- THÊM TRẬN ĐẤU MỚI ---")

    match_id = string_input("ID").upper()

    if find_match(match_id, match_list):
        print("Lỗi mã ID trận đấu đã tồn tại")
        logging.warning(f"Match ID {match_id} already exists")
        return

    team_a = string_input("đội a").upper()
    team_b = string_input("đội b").upper()

    match_list.append(
        {
            "match_id": match_id,
            "team_a": team_a,
            "team_b": team_b,
            "score_a": 0,
            "score_b": 0,
            "status": "Pending",
        }
    )
    print(f"\nThành công: Đã thêm trận đấu {match_id}.")
    logging.info(f"Match {match_id} added successfully")


def update_score(match_list: list):
    print("\n--- CẬP NHẬP TỈ SỐ TRẬN ĐẤU ---")
    match_id = string_input("ID").upper()

    m = find_match(match_id, match_list)

    if not m:
        print("Không tìm thấy trận đấu")
        logging.warning(f"User tried to update non-existing match {match_id}")
        return

    score_a = int_input("đội a")
    score_b = int_input("đội b")

    if score_a == 0 and score_b == 0:
        confirm = (
            input(
                "Tỷ số đang là 0-0. Trọng tài có xác nhận trận đã hoàn thành không? (y/n): "
            )
            .strip()
            .lower()
        )
        m["status"] = "Completed" if confirm == "y" else "Pending"
    else:
        m["status"] = "Completed"

    m["score_a"] = score_a
    m["score_b"] = score_b
    print(f"\nThành công: Đã cập nhật tỷ số trận đấu {match_id}.")
    logging.info(f"Match {match_id} score updated successfully")


def generate_report(match_list: list):
    print("\n--- BÁO CÁO THỐNG KÊ GIẢI ĐẤU ---")
    completed_matches = [m for m in match_list if m["status"] == "Completed"]

    if not completed_matches:
        print("Chưa có trận đấu nào hoàn thành")
        print("Tổng số trận đã hoàn thành: 0")
        return

    for m in completed_matches:
        winner = determine_winner(m)

        print(
            f"{m['match_id']}: {m['team_a']} {m['score_a']}-{m['score_b']} {m['team_b']} | Kết quả: {winner}"
        )

    print(f"\nTổng số trận đã hoàn thành: {len(completed_matches)}")
    logging.info("User generated tournament report.")


def main():
    while True:
        choice = input("""\n===== HỆ THỐNG QUẢN LÝ GIẢI ĐẤU RIKKEI ESPORTS =====
1. Hiển thị lịch thi đấu & Kết quả
2. Thêm trận đấu mới
3. Cập nhật tỷ số trận đấu
4. Báo cáo thống kê
5. Thoát chương trình
==================================================
Chọn chức năng (1-5): """).strip()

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
                print("Đang thoát hệ thống giải đấu.")
                logging.info("Tournament system shut down normally.")
                break
            case _:
                print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1-5.")
                logging.warning("Invalid menu choice selected.")


if __name__ == "__main__":
    main()
