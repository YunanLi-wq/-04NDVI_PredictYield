# This is a sample Python script.

# Press ⌃R to execute it or replace it with your code.
# Press Double ⇧ to search everywhere for classes, files, tool windows, actions, and settings.
import numpy as np
import os

import pandas as pd
def getfile_name(file_dir):
    for root, dirs, files in os.walk(file_dir):
        #  print(root) #当前目录路径
        #  print(dirs) #当前路径下所有子目录
        #  print(files) #当前路径下所有非目录子文件
        return files
def getdir_name(file_dir):
    for root, dirs, files in os.walk(file_dir):
        #  print(root) #当前目录路径
        #  print(dirs) #当前路径下所有子目录
        #  print(files) #当前路径下所有非目录子文件
        return dirs
def makedir(pathname):
    if not os.path.exists(pathname):
        os.mkdir(pathname)
def DataChange(string):
    string = string.replace('\n', '')
    string = string.replace('[', '')
    string = string.replace(']', '')
    string = string.split(' ')
    while '' in string:
        string.remove('')
    res = [eval(i) for i in string]
    bands = {'01':res[0],'02':res[1],'03':res[2],'04':res[3],
             '05':res[4],'06':res[5],'07':res[6],'08':res[7],
             '8A':res[8],'09':res[9],'10':res[10],'11':res[11],'12':res[12]}
    return bands
def NDRE(bands):
    B08 = bands['08']
    B05 = bands['05']
    if (B08 + B05) !=0:
        ndre = (B08 - B05) / (B08 + B05)
    else:
        ndre = None
    return ndre
def EVI(bands):
    B08 = bands['08']
    B04 = bands['04']
    B02 = bands['02']
    if ((B08 + 6.0 * B04 - 7.5 * B02) + 1.0) != 0 :
        index = 2.5 * (B08 - B04) / ((B08 + 6.0 * B04 - 7.5 * B02) + 1.0);
    else:
        index = None
    return index
def NDII(bands):
    B08 = bands['08']
    B11 = bands['11']
    if (B08 + B11) != 0:
        index = (B08 - B11) / (B08 + B11)
    else:
        index = None
    return index
def NMDI(bands):
    B08 = bands['08']
    B11 = bands['11']
    B12 = bands['12']
    if (B08 + (B11-B12)) != 0:
        index = (B08 - (B11-B12)) / (B08 + (B11-B12))
    else:
        index = None
    return index
def GNDVI(bands):
    B08 = bands['08']
    B03 = bands['03']
    if (B08 + B03) != 0 :
        index = (B08 - B03) / (B08 + B03)
    else:
        index = None
    return index

Address = '/Users/liyunan/Downloads/Example_data/'
dir =Address +  'Data_NDVI_remove_boundaries'
resultdir = Address+'Daily/'
makedir(resultdir)
parameter = ['NDVI','NDMI','GDVI','GVMI','NDRE','EVI','NDII','NMDI','GNDVI','cloudy_possible']

folders = getdir_name(dir)
for folder in range(len(folders)):
    print(folder, folders[folder])
    files = getfile_name(dir+'/'+folders[folder])
    files.sort()

    Datelist = []
    for f in files:
        if '.csv' not in f:
            files.remove(f)
        else:
            Date = f[-14:-4]
            Datelist.append(Date)

    result =pd.DataFrame()
    result['Date'] = Datelist

    for p in parameter:
        plist = []
        for f in files:
            df = pd.read_csv(dir+'/'+folders[folder]+'/'+f,index_col=0)

            plist.append(df[p].mean())
        result[p] = plist
    result.to_csv(resultdir+folders[folder]+'.csv')

