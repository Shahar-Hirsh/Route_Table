
def is_ip_valid(ip_address):
    """
    checks if the ip is valid
    :param ip_address: the ip to check
    :type ip_address: str
    :return: if the ip is valid
    :rtype: bool
    """

    valid = True
    list_ip = ip_address.split('.')
    if len(list_ip) == 4:
        for i in list_ip:
            if not i.isdigit() or not int(i) <= 255:
                valid = False
                break
    else:
        valid = False

    return valid

def apply_mask(ip, mask):
    """
    applying the mask on the ip
    :param ip: the ip
    :param mask: the mask
    :type ip: str
    :type mask: str
    :return: the masked ip
    :rtype:str
    """
    ip_parts = ip.split('.')
    mask_parts = mask.split('.')
    ret = []

    for num in range(4):
        ans = str(int(ip_parts[num]) & int(mask_parts[num]))
        ret.append(ans)

    return ".".join(ret)


rows = []
with open ("table.txt", "r") as f:
    for line in f:
        rows.append(line.split())


while True:
    ip = input("Enter an ip address or 1 to exit - ")

    if ip == '1':
        break
    elif is_ip_valid(ip):
        for row in rows[::-1]:

            maskedIp = apply_mask(ip, row[1])

            if maskedIp == row[0]:
                print("the Interface:", row[-1])
                break
    else:
        print("Oops invalid ip address - try again")

print("Bye Bye")




