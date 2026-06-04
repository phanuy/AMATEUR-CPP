def von(laisuat,von,thoihan):
    vontichluy=von
    for i in range(thoihan):
         vontichluy+=vontichluy*(laisuat/100)
    return vontichluy
laisuat,von,thoihan=map(float,input().split())
von(laisuat,von,thoihan)
