W, H = 39, 22
for j in range(H):
    row = ''
    for i in range(W):
        x = i - W//2
        if j<=1 and abs(x)<=j:
            c = '*'
        elif 18<=j<H and abs(x)<=1:
            c = '|'
        elif 2<=j<=17 and abs(x)<=(j-2)*0.55:
            if abs(x)>=(j-2)*0.55-1.2:
                c = '#'
            elif (i*7+j*3)%13==0:
                c = 'o'
            else:
                c = '^'
        else:
            c = ' '
        row += c
    print(row.rstrip())