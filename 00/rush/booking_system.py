import json

DATA_FILE = "seats_data.json"


def create_default_seats() -> list[dict]:
    """สร้างรายการที่นั่งเรียนเริ่มต้น (list of dicts)"""
    seats = []
    zones = ["A", "B"]
    for zone in zones:
        for num in range(1, 6):
            seat_id = f"{zone}{num}"
            has_power = True if zone == "A" else False
            seats.append({
                "seat_id": seat_id,
                "zone": zone,
                "has_power": has_power,
                "status": "available",  # "available" หรือ "booked"
                "student_id": None,
                "student_name": None,
            })
    return seats


def load_or_init_seats(filepath: str = DATA_FILE) -> list[dict]:
    """โหลดข้อมูลที่นั่งจากไฟล์ JSON ถ้ายังไม่มีให้สร้างใหม่และคืนค่า list"""
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
            if isinstance(data, list) and len(data) > 0:
                return data
    except (FileNotFoundError, json.JSONDecodeError):
        pass
    return create_default_seats()


def save_seats(seats: list[dict], filepath: str = DATA_FILE) -> bool:
    """บันทึกสถานะที่นั่งลงไฟล์ JSON"""
    try:
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(seats, f, ensure_ascii=False, indent=2)
        return True
    except OSError:
        return False


def find_seat(seats: list[dict], seat_id: str) -> dict | None:
    """ค้นหาที่นั่งตามรหัส เช่น A1, B3"""
    normalized = seat_id.strip().upper()
    for seat in seats:
        if seat["seat_id"] == normalized:
            return seat
    return None


def count_student_bookings(seats: list[dict], student_id: str) -> int:
    """นับจำนวนที่นั่งที่รหัสนักศึกษาคนนี้จองไปแล้ว"""
    count = 0
    for seat in seats:
        if seat["status"] == "booked" and seat["student_id"] == student_id:
            count += 1
    return count


def book_seat(
    seats: list[dict],
    seat_id: str,
    student_id: str,
    student_name: str,
    require_power: bool = False,
) -> tuple[bool, str]:
    """
    จองที่นั่ง พร้อมตรวจสอบ 3 กฎสำคัญ:
    1) ที่นั่งต้องมีอยู่จริงและยังไม่ถูกจอง (ห้ามจองซ้ำที่นั่งเดิม)
    2) นักศึกษา 1 คนจองได้สูงสุดไม่เกิน 2 ที่นั่ง
    3) หากเลือกเงื่อนไขต้องมีปลั๊กไฟ ที่นั่งต้องรองรับปลั๊กไฟ (has_power == True)
    """
    seat = find_seat(seats, seat_id)
    if seat is None:
        return False, "ไม่พบรหัสที่นั่งที่ระบุ (ตัวอย่างที่นั่ง: A1-A5, B1-B5)"

    # กฎข้อที่ 1: ห้ามจองซ้ำที่นั่งที่ถูกจองไปแล้ว
    if seat["status"] == "booked":
        return False, f"ที่นั่ง {seat['seat_id']} ถูกจองโดย {seat['student_name']} ({seat['student_id']}) แล้ว"

    # กฎข้อที่ 2: จำกัดโควตาสูงสุด 2 ที่นั่งต่อนักศึกษา 1 คน
    current_count = count_student_bookings(seats, student_id)
    if current_count >= 2:
        return False, f"รหัสนักศึกษา {student_id} จองครบโควตาสูงสุด 2 ที่นั่งแล้ว"

    # กฎข้อที่ 3: ตรวจสอบเงื่อนไขปลั๊กไฟ
    if require_power and not seat["has_power"]:
        return False, f"ที่นั่ง {seat['seat_id']} ไม่มีปลั๊กไฟ (โซน A เท่านั้นที่มีปลั๊กไฟ)"

    seat["status"] = "booked"
    seat["student_id"] = student_id
    seat["student_name"] = student_name
    return True, f"จองที่นั่ง {seat['seat_id']} สำเร็จสำหรับ {student_name} ({student_id})"


def cancel_booking(seats: list[dict], seat_id: str, student_id: str) -> tuple[bool, str]:
    """ยกเลิกการจองที่นั่ง (ต้องตรงกับรหัสนักศึกษาผู้จอง)"""
    seat = find_seat(seats, seat_id)
    if seat is None:
        return False, "ไม่พบรหัสที่นั่งที่ระบุ"

    if seat["status"] != "booked":
        return False, f"ที่นั่ง {seat['seat_id']} ยังว่างอยู่ ไม่มีการจองให้ยกเลิก"

    if seat["student_id"] != student_id:
        return False, "ไม่สามารถยกเลิกได้ เนื่องจากรหัสนักศึกษาไม่ตรงกับผู้จอง"

    seat["status"] = "available"
    seat["student_id"] = None
    seat["student_name"] = None
    return True, f"ยกเลิกการจองที่นั่ง {seat['seat_id']} เรียบร้อยแล้ว"


def search_seats(seats: list[dict], filter_mode: str, keyword: str = "") -> list[dict]:
    """
    อัลกอริทึมประมวลผลข้อมูลที่ 1: ค้นหาและกรองที่นั่งแบบมีเงื่อนไข
    filter_mode: 'available', 'booked', 'power', 'student'
    """
    results = []
    kw = keyword.strip().lower()

    for seat in seats:
        if filter_mode == "available" and seat["status"] == "available":
            results.append(seat)
        elif filter_mode == "booked" and seat["status"] == "booked":
            results.append(seat)
        elif filter_mode == "power" and seat["has_power"] and seat["status"] == "available":
            results.append(seat)
        elif filter_mode == "student" and seat["status"] == "booked":
            sid = (seat["student_id"] or "").lower()
            sname = (seat["student_name"] or "").lower()
            if kw and (kw in sid or kw in sname):
                results.append(seat)

    return results


def summarize_occupancy(seats: list[dict]) -> dict:
    """
    อัลกอริทึมประมวลผลข้อมูลที่ 2: คำนวณสถิติและอัตราการเข้าใช้ที่นั่ง (return dict)
    """
    total = len(seats)
    booked = 0
    power_available = 0
    zone_stats = {}

    for seat in seats:
        z = seat["zone"]
        if z not in zone_stats:
            zone_stats[z] = {"total": 0, "booked": 0}
        zone_stats[z]["total"] += 1

        if seat["status"] == "booked":
            booked += 1
            zone_stats[z]["booked"] += 1
        elif seat["has_power"]:
            power_available += 1

    available = total - booked
    occupancy_rate = round((booked / total) * 100, 1) if total > 0 else 0.0

    return {
        "total": total,
        "booked": booked,
        "available": available,
        "power_available": power_available,
        "occupancy_rate": occupancy_rate,
        "zones": zone_stats,
    }
