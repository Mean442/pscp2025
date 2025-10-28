"""main"""
def main():
    """main"""
    mac = input().strip()

    def is_hex(s):
        for c in s:
            if not (c.isdigit() or c.lower() in 'abcdef'):
                return False
        return True

    def check_mac_1(mac):
        parts = mac.split('-')
        if len(parts) != 6:
            return False
        for p in parts:
            if len(p) != 2 or not is_hex(p):
                return False
        return True

    def check_mac_2(mac):
        parts = mac.split(':')
        if len(parts) != 6:
            return False
        for p in parts:
            if len(p) != 2 or not is_hex(p):
                return False
        return True

    def check_mac_3(mac):
        parts = mac.split('.')
        if len(parts) != 3:
            return False
        for p in parts:
            if len(p) != 4 or not is_hex(p):
                return False
        return True

    if check_mac_1(mac):
        print("VALID 1")
    elif check_mac_2(mac):
        print("VALID 2")
    elif check_mac_3(mac):
        print("VALID 3")
    else:
        print("ERROR")
main()
