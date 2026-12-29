def ist_schaltjahr(jahr: int) -> bool:
    if jahr % 400 == 0:
        return True
    elif jahr % 100 == 0:
        return False
    elif jahr % 4 == 0:
        return True
    else:
        return False


if __name__ == '__main__':
    print(ist_schaltjahr(123))   # False
    print(ist_schaltjahr(1900))  # False
    print(ist_schaltjahr(2004))  # True
    print(ist_schaltjahr(2000))  # True
    print(ist_schaltjahr(8))     # True
