import random
import string

def generate_assignment_code():
    pool = string.ascii_uppercase + string.digits
    random_chars = random.choices(pool, k=4)
    code = "PY-" + "".join(random_chars)
    return code