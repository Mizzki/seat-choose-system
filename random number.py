import random
import string

def generate_booking_reference(used_refs):
    characters = string.ascii_uppercase + string.digits  # 26 letters + 10 numbers
    while True:
        ref = ''.join(random.choices(characters, k=8))
        if ref not in used_refs:
            used_refs.add(ref)
            return ref
