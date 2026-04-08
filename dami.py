import csv

def reader_csv(path):
    f = open(path)
    reader = csv.reader(f)
    return list(reader)[1:]