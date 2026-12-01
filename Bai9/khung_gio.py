
def parse_hour(text):
    text = text.strip()
    if len(text) != 5:
        return None
    if text[2] != ":":
        return None
    if not (text[0:2].isdigit() and text[3:5].isdigit()):
        return None
    hour = int(text[0:2])
    minute = int(text[3:5])
    if hour < 0 or hour > 23:
        return None
    if minute < 0 or minute > 59:
        return None
    return hour


def count_by_hour(times):
    counts = [0] * 24
    invalid_count = 0
    for time_text in times:
        hour = parse_hour(time_text)
        if hour is None:
            invalid_count += 1
        else:
            counts[hour] += 1
    return counts, invalid_count


def peak_hour_message(times):
    counts, invalid_count = count_by_hour(times)
    if sum(counts) == 0:
        return f"Chưa có đơn hàng hợp lệ. Bỏ qua {invalid_count} dòng lỗi."
    peak_hour = 0
    max_count = counts[0]
    for hour in range(1, 24):
        if counts[hour] > max_count:
            max_count = counts[hour]
            peak_hour = hour
    return (
        f"Giờ cao điểm: {peak_hour:02d}:00 - "
        f"{peak_hour:02d}:59 ({max_count} đơn). "
        f"Bỏ qua {invalid_count} dòng lỗi."
    )
