def flug_weite(weite: float) -> int:
    if weite > 198.7:
        return 1
    elif weite > 197.1:
        return 2
    elif weite > 195:
        return 3
    elif weite == 193.67:
        return 4
    elif weite >= 100 and weite <= 150:
        return 20
    elif weite >= 20 and weite <= 50:
        print("Achtung Unfall - Rettung rufen")

    return 0


if __name__ == '__main__':
    print(flug_weite(199))
    print(flug_weite(198))
    print(flug_weite(196))
    print(flug_weite(193.67))
    print(flug_weite(120))
    print(flug_weite(33))
