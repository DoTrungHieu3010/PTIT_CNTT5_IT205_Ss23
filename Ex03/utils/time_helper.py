from datetime import datetime, timedelta

def calculate_eta(depart_time_str, duration_min):
    depart_time = datetime.strptime(depart_time_str, "%Y-%m-%d %H:%M:%S")
    eta = depart_time + timedelta(minutes=duration_min)
    return eta