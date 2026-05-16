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


Address = '/Users/liyunan/Downloads/Example_data/'
dir =Address +  '2016_2020_Data_NDVI'

NDMIdir = Address + '2016_2020_Data_NDMI'
GDVIdir = Address + '2016_2020_Data_GDVI'
GVMIdir = Address + '2016_2020_Data_GVMI'
makedir(NDMIdir)
makedir(GDVIdir)
makedir(GVMIdir)

DailyNDMI = Address + 'DailyNDMI'
DailyGDVI = Address + 'DailyGDVI'
DailyGVMI = Address + 'DailyGVMI'
makedir(DailyNDMI)
makedir(DailyGDVI)
makedir(DailyGVMI)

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
def NDMI(b08, b11):
    ndmi = (b08-b11)/(b08+b11)
    return ndmi
def GDVI(b08, b03):
    gdvi = b08-b03
    return gdvi
def GVMI(B08, B12):
    gvmi = ((B08 + 0.1) - (B12 + 0.02)) / ((B08 + 0.1) + (B12 + 0.02))
    return gvmi
folders = getdir_name(dir)
for folder in range(len(folders)):
    print(folder, folders[folder])
    files = getfile_name(dir+'/'+folders[folder])
    makedir(NDMIdir+'/'+folders[folder])
    makedir(GDVIdir + '/' + folders[folder])
    makedir(GVMIdir + '/' + folders[folder])
    CLoudyPossibleList = []
    DayNDMI = []
    DayGDVI = []
    DayGVMI = []
    Datelist = []
    for f in files:
        if '.csv' in f:
            Date = f[-14:-4]
            Datelist.append(Date)
            df = pd.read_csv(dir+'/'+folders[folder]+'/'+f,index_col=0)
            CloudyPossible = df['cloudy_possible'].mean()
            CLoudyPossibleList.append(CloudyPossible)
            dfNDMI = df.drop(['NDVI'],axis=1)
            dfGDVI = df.drop(['NDVI'],axis=1)
            dfGVMI = df.drop(['NDVI'],axis=1)

            NDMIlist = []
            GDVIlist = []
            GVMIlist = []
            for i in range(len(df)):
                string = df['All_bands'][i]
                B = DataChange(string)
                ndmi = NDMI(B['08'],B['11'])
                NDMIlist.append(ndmi)
                gdvi = GDVI(B['08'],B['03'])
                GDVIlist.append(gdvi)
                gvmi = GVMI(B['08'],B['12'])
                GVMIlist.append(gvmi)
            dfNDMI['NDMI'] = NDMIlist
            dfGDVI['GDVI'] = GDVIlist
            dfGVMI['GVMI'] = GVMIlist

            dfNDMI.to_csv(NDMIdir+'/'+folders[folder]+'/'+ f)
            dfGDVI.to_csv(GDVIdir+'/'+folders[folder]+'/'+ f)
            dfGVMI.to_csv(GVMIdir+'/'+folders[folder]+'/'+ f)

            DayNDMI.append(dfNDMI['NDMI'].mean())
            DayGDVI.append(dfGDVI['GDVI'].mean())
            DayGVMI.append(dfGVMI['GVMI'].mean())

    dfDayNDMI = {'Date': Datelist,'NDMI': DayNDMI,'cloudy_possible':CLoudyPossibleList}
    dfDayNDMI = pd.DataFrame(dfDayNDMI)
    dfDayNDMI.to_csv(DailyNDMI+ '/' + folders[folder] +'.csv')

    dfDayGDVI = {'Date': Datelist,'GDVI': DayGDVI,'cloudy_possible':CLoudyPossibleList}
    dfDayGDVI = pd.DataFrame(dfDayGDVI)
    dfDayGDVI.to_csv(DailyGDVI+ '/' + folders[folder] +'.csv')

    dfDayGVMI = {'Date': Datelist,'GVMI': DayGVMI,'cloudy_possible':CLoudyPossibleList}
    dfDayGVMI = pd.DataFrame(dfDayGVMI)
    dfDayGVMI.to_csv(DailyGVMI+ '/' + folders[folder] +'.csv')
# See PyCharm help at https://www.jetbrains.com/help/pycharm/
