def verzinsen(betrag, jahre = 1, zinsen = 10.0):
    print(f'{betrag}, {jahre}, {zinsen}')


if __name__ == '__main__':
    verzinsen(1000)
    verzinsen(1000, 2, 5)
    verzinsen(1000, zinsen = 20, jahre = 10)
    verzinsen(1000, jahre = 5)
    # geht nicht
    # verzinsen(zinsen = 3, 1000)
    verzinsen(zinsen = 4, jahre = 5, betrag = 9000)
    x = {1:2, 3:4}
    help(x)





