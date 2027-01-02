import time
W, H = 39, 22
frame = 0
print('\033[2J\033[H', end='')
while True:
    out = []
    for j in range(H):
        row = ''
        for i in range(W):
            x = i - W//2
            if j<=1 and abs(x)<=j:
                c = '*' if frame%6<4 else '+'
            elif 18<=j<H and abs(x)<=1:
                c = '|'
            elif 2<=j<=17 and abs(x)<=(j-2)*0.55:
                if abs(x)>=(j-2)*0.55-1.2:
                    c = '#'
                elif (i*7+j*3+frame)%13==0:
                    c = 'o'
                else:
                    c = '^'
            else:
                c = ' '
            row += c
        out.append(row.rstrip())
    print('\033[H' + '\n'.join(out), flush=True)
    frame += 1
    time.sleep(0.15)