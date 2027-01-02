import time
W, H = 39, 22
frame = 0
print('\033[2J\033[H', end='')
while True:
    col = {
        '*': '\033[93m',
        '+': '\033[93m',
        '|': '\033[33m',
        '#': '\033[32m',
        'o': '\033[9' + str(1+frame%6) + 'm',
        '^': '\033[92m',
        '.': '\033[97m',
    }
    out = []
    snow = {((k*11+frame//2)%W, (k*7+frame)%H) for k in range(6)}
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
            elif (i,j) in snow:
                c = '.'
            else:
                c = ' '
            row += c if c==' ' else col[c]+c+'\033[0m'
        out.append(row.rstrip() + '\033[K')
    out.append('\033[9' + str(1+frame%6) + 'm' + ('Merry Christmas   '*2)[frame%18:frame%18+18].center(W) + '\033[0m')
    print('\033[H' + '\n'.join(out), flush=True)
    frame += 1
    time.sleep(0.15)