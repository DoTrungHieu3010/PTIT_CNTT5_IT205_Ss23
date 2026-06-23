def check_duplicate_id(flight_id, flight_list):
    clean_id = flight_id.strip().upper()
    for flight in flight_list:
        if flight["flight_id"] == clean_id:
            return True
    return False