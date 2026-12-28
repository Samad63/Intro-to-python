readings = [23, 25, -999, 24, 150, 22]
for r in readings:
    if r == -999: # sensor error code
        print("skip error")
        continue # go to next item
    if r > 100:
        print("ALRAM:", r)
        break # leave the loop
    print("ok", r)
print("monitoring stopped")
