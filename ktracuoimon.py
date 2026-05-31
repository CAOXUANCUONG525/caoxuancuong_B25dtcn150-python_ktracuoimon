
players = [
    {
        "ma_ct": "CR7",
        "ten_ct": "Cristiano Ronaldo",
        "so_tran": 20,
        "ban_thang": 15,
        "kien_tao": 5,
        "diem_thanh_tich": 35,
        "danh_hieu": "Bạc"
    },
    {
        "ma_ct": "M10",
        "ten_ct": "Lionel Messi",
        "so_tran": 18,
        "ban_thang": 22,
        "kien_tao": 10,
        "diem_thanh_tich": 54,
        "danh_hieu": "Vàng"
    },
    {
        "ma_ct": "NEY11",
        "ten_ct": "Neymar Jr",
        "so_tran": 15,
        "ban_thang": 8,
        "kien_tao": 7,
        "diem_thanh_tich": 23,
        "danh_hieu": "Bạc"
    },
    {
        "ma_ct": "MB7",
        "ten_ct": "Kylian Mbappe",
        "so_tran": 17,
        "ban_thang": 18,
        "kien_tao": 4,
        "diem_thanh_tich": 40,
        "danh_hieu": "Bạc"
    },
    {
        "ma_ct": "HM9",
        "ten_ct": "Harry Kane",
        "so_tran": 14,
        "ban_thang": 5,
        "kien_tao": 2,
        "diem_thanh_tich": 12,
        "danh_hieu": "Đồng"
    }
]

def hien_thi(ds):
    if not ds:
        print("Không có dữ liệu!")
        return

    print("-" * 90)
    print(f"{'Mã':<10}{'Tên':<20}{'Trận':<10}{'B.Thắng':<10}{'K.Tạo':<10}{'Điểm':<10}{'Danh hiệu'}")
    print("-" * 90)

    for p in ds:
        print(
            f"{p['ma_ct']:<10}"
            f"{p['ten_ct']:<20}"
            f"{p['so_tran']:<10}"
            f"{p['ban_thang']:<10}"
            f"{p['kien_tao']:<10}"
            f"{p['diem_thanh_tich']:<10}"
            f"{p['danh_hieu']}"
        )

while True:
    print("\n===== QUẢN LÝ CẦU THỦ =====")
    print("1. Hiển thị danh sách cầu thủ")
    print("2. Thêm mới cầu thủ")
    print("3. Cập nhật thông tin cầu thủ")
    print("4. Xóa cầu thủ")
    print("5. Tìm kiếm cầu thủ")
    print("6. Sắp xếp danh sách cầu thủ")
    print("7. Thống kê danh hiệu")
    print("8. Thống kê số lượng theo danh hiệu")
    print("9. Cầu thủ nhiều và ít thành tích nhất")
    print("0. Thoát")

    choice = input("Nhập lựa chọn: ")

    match choice:

        case "1":
            hien_thi(players)

        case "2":
            ma_ct = input("Mã cầu thủ: ")

            if any(p["ma_ct"] == ma_ct for p in players):
                print("Mã cầu thủ đã tồn tại!")
                continue

            ten_ct = input("Tên cầu thủ: ")
            so_tran = int(input("Số trận: "))
            ban_thang = int(input("Bàn thắng: "))
            kien_tao = int(input("Kiến tạo: "))

            diem = ban_thang * 2 + kien_tao

            if diem > 40:
                danh_hieu = "Vàng"
            elif diem > 20:
                danh_hieu = "Bạc"
            else:
                danh_hieu = "Đồng"

            players.append({
                "ma_ct": ma_ct,
                "ten_ct": ten_ct,
                "so_tran": so_tran,
                "ban_thang": ban_thang,
                "kien_tao": kien_tao,
                "diem_thanh_tich": diem,
                "danh_hieu": danh_hieu
            })

            print("Thêm thành công!")

        case "3":
            ma_ct = input("Nhập mã cầu thủ: ")

            for p in players:
                if p["ma_ct"] == ma_ct:
                    p["ban_thang"] = int(input("Bàn thắng mới: "))
                    p["kien_tao"] = int(input("Kiến tạo mới: "))

                    p["diem_thanh_tich"] = p["ban_thang"] * 2 + p["kien_tao"]

                    if p["diem_thanh_tich"] > 40:
                        p["danh_hieu"] = "Vàng"
                    elif p["diem_thanh_tich"] > 20:
                        p["danh_hieu"] = "Bạc"
                    else:
                        p["danh_hieu"] = "Đồng"

                    print("Cập nhật thành công!")
                    break
            else:
                print("Không tìm thấy cầu thủ!")

        case "4":
            ma_ct = input("Nhập mã cầu thủ cần xóa: ")

            for p in players:
                if p["ma_ct"] == ma_ct:
                    xac_nhan = input("Bạn có chắc muốn xóa? (y/n): ")

                    if xac_nhan.lower() == "y":
                        players.remove(p)
                        print("Xóa thành công!")
                    break
            else:
                print("Không tìm thấy cầu thủ!")

        case "5":
            tu_khoa = input("Nhập mã hoặc tên cầu thủ: ").lower()

            ket_qua = [
                p for p in players
                if tu_khoa in p["ma_ct"].lower()
                or tu_khoa in p["ten_ct"].lower()
            ]

            hien_thi(ket_qua)

        case "6":
            print("1. Sắp xếp theo điểm")
            print("2. Sắp xếp theo bàn thắng")

            chon = input("Chọn: ")

            if chon == "1":
                players.sort(key=lambda x: x["diem_thanh_tich"], reverse=True)
            else:
                players.sort(key=lambda x: x["ban_thang"], reverse=True)

            hien_thi(players)

        case "7":
            vang = sum(1 for p in players if p["danh_hieu"] == "Vàng")
            bac = sum(1 for p in players if p["danh_hieu"] == "Bạc")
            dong = sum(1 for p in players if p["danh_hieu"] == "Đồng")

            print("Vàng:", vang)
            print("Bạc:", bac)
            print("Đồng:", dong)

        case "8":
            thong_ke = {}

            for p in players:
                dh = p["danh_hieu"]
                thong_ke[dh] = thong_ke.get(dh, 0) + 1

            print("Thống kê theo danh hiệu:")
            for k, v in thong_ke.items():
                print(f"{k}: {v}")

        case "9":
            if players:
                max_ct = max(players, key=lambda x: x["diem_thanh_tich"])
                min_ct = min(players, key=lambda x: x["diem_thanh_tich"])

                print("\nCầu thủ thành tích cao nhất:")
                hien_thi([max_ct])

                print("\nCầu thủ thành tích thấp nhất:")
                hien_thi([min_ct])

        case "0":
            print("Thoát chương trình!")
            break

        case _:
            print("Lựa chọn không hợp lệ!")

