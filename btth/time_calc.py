from datetime import datetime as dt

def evaluate_flex_time(attendance_book):
    print("\n--- ĐÁNH GIÁ VI PHẠM ---")
    for employee in attendance_book:
        check_in = employee["times"][0]
        check_out = employee["times"][1]
        if check_out is None:
            print(
                f"{employee['id']} - "
                f"Chưa hoàn thành chấm công."
            )
            continue
        check_in_time = dt.strptime(check_in,"%H:%M")
        check_out_time = dt.strptime(check_out,"%H:%M")
        latest_allowed = dt.strptime("10:00","%H:%M")

        if check_in_time > latest_allowed:
            print(
                f"{employee['id']} - "
                f"Vi phạm: Đến muộn quá 90 phút."
            )
        else:
            working_hours = (check_out_time - check_in_time).seconds / 3600

            if working_hours < 9:
                print(
                    f"{employee['id']} - "
                    f"Vi phạm: Về sớm, chưa hoàn thành đủ 9 tiếng bù giờ."
                )
            else:
                print(
                    f"{employee['id']} - "
                    f"Hợp lệ: Hoàn thành ca làm việc."
                )