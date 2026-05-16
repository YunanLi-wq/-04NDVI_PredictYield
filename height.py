import pandas as pd
import requests
import json
from shapely.geometry import Point, Polygon
from filefilder import finder
import os
import time

def getfile_name(file_dir):
    for root, dirs, files in os.walk(file_dir):
        #  print(root) #当前目录路径
        #  print(dirs) #当前路径下所有子目录
        #  print(files) #当前路径下所有非目录子文件
        return files
coordir = '../field_coordinates/'
# files = getfile_name(coordir)
# print(files)
crops = pd.read_csv('../download_data/Field_id_infor.csv',index_col=0)
def evlation(lon,lat):
    # lat, lon = (51.034008,-2.854984)
    url = f"https://api.opentopodata.org/v1/aster30m?locations={lat},{lon}"
    r = requests.get(url)

    data = r.json()
    print(data)
    return data['results'][0]['elevation']

def PolygonBoundaries(CFT):
    newcrop = crops[crops['Field_id']==CFT].reset_index(drop=True)
    newfld = json.loads(newcrop['Polygon boundaries'][0])
    return newfld

def Remove_boundaries_folder(CFT):
    df = pd.read_csv(coordir + str(CFT) + '.csv', index_col=0)
    inboundaries = []
    elevation =  []
    newfld = PolygonBoundaries(CFT)
    poly = Polygon(newfld)
    starttime = time.monotonic()
    while True:
        for i in range(len(df)):

            print("tick")
            time.sleep(1.0 - ((time.monotonic() - starttime) % 1.0))

            lon = float(df['Longitude'][i])
            lat = float(df['Latitude'][i])
            elevation.append(evlation(lon,lat))
            point = Point(float(df['Longitude'][i]), float(df['Latitude'][i]))
            if poly.contains(point) == True:
                inboundaries.append(1)
            else:
                inboundaries.append(0)
    df['InBoundaries'] = inboundaries
    df['elevation'] = elevation
    df.to_csv(coordir + str(CFT) + '.csv')

print(crops)
Height = []
heightDiff =[]
for f in range(len(crops)):
    CFT = crops['Field_id'][f]
    print(f, CFT)
    starttime = time.monotonic()
    lon1, la1, lon2, la2 =  eval(crops['boundaries box'][f])
    lon = (lon1 + lon2)/2
    lat = (la1 + la2)/2
    print("tick1")
    time.sleep(1.0 - ((time.monotonic() - starttime) % 1.0))
    Height.append(evlation(lon, lat))
    print("tick2")
    time.sleep(1.0 - ((time.monotonic() - starttime) % 1.0))
    height1 = evlation(lon1, la1)
    print("tick3")
    time.sleep(1.0 - ((time.monotonic() - starttime) % 1.0))
    height2 = evlation(lon2, la2)
    heightDiff.append(abs(height2-height1))

crops['Height'] = Height
crops['HeightDifference'] = heightDiff
crops.to_csv('../download_data/Field_id_infor.csv')
