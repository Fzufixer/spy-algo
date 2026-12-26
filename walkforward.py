def folds(n_days, train, test):
    return range(train, n_days, test)


def win(f, days, d0, d1):
    m = f["date"] >= days[d0]
    if d1 < len(days):
        m &= f["date"] < days[d1]
    return f[m]
