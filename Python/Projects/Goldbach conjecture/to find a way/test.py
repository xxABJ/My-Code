def round_down(x):

    if str(x)[-1] in ['1', '2', '3', '4', '5', '6', '7', '8', '9']:
        return x - int(str(x)[-1])

    else:
        return x


print(round_down(121))