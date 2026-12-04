# import sys
import csv

# base = int(sys.argv[1], 16)
# shifted = base << 0x04
# sub = shifted - base
# final = sub << 0x02
# print(((base << 0x04) - base) << 0x02)
with open('rankvalues.csv') as csvfile:
    reader = csv.reader(csvfile, delimiter=',')
    next(reader)
    stage = 1
    count = 0
    for row in reader:
        base = int(row[1], 16)
        if count == 1:
            print(f'{row[0]}\tStage {stage:2d}\t {((base << 0x04) - base) << 0x02}f')
        count += 1
        if count >= 3:
            stage += 1
            count = 0