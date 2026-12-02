
cnt = 0
for num in range(210, 261):
    num_bin = str(bin(num)[2:])
    print(num_bin)
    start, end = num_bin[0:-2], num_bin[-2:]
    print(start, end)

    cnt_ones = 0
    for sym in start:
        if sym == "1":
            cnt_ones += 1

    if (cnt_ones % 2 == 0 and end == "00") or (cnt_ones % 2 == 1 and end == "10"):
        cnt += 1

print(cnt)



