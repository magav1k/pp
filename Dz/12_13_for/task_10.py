combo_count=0
for pen in range(0,8+1):
    for pencil in range(0,15+1):
        for eraser in range(0,30+1):
            if pen * 7 + pencil * 4 + eraser * 2 == 60 and pen + pencil + eraser == 15:
                print(f"pen = {pen:2} pencil = {pencil:2} eraser = {eraser:2}")
                combo_count+=1
print (f"комбинаций: {combo_count}")                