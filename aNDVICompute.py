import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime
from math import e
from scipy.optimize import curve_fit
from sklearn import preprocessing
from sklearn.metrics import mean_squared_error
import math
import sklearn.metrics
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
from sklearn.linear_model import LinearRegression
def days(day1, day2):
    if len(day1)>10:
        date1 = datetime.strptime(day1, "%Y-%m-%d %H:%M:%S")
    else:
        date1 = datetime.strptime(day1, "%Y-%m-%d")
    if len(day2)>10:
        date2 = datetime.strptime(day2, "%Y-%m-%d %H:%M:%S")
    else:
        date2 = datetime.strptime(day2, "%Y-%m-%d")
    return (date2-date1).days
def StagesDay(datelist):
    startdate = datelist[0][0:10]
    enddate = datelist[-1][0:10]
    return startdate,enddate
def intergral(df,index,x1,x2):
    y1 = 0
    y2 = 0
    for i in range(7):
        y1 =  y1 + (df['a'+str(i)][index]/(i+1))*x1**(i+1)
        y2 =  y2 + (df['a'+str(i)][index]/(i+1))*x2**(i+1)
    return abs(y1-y2)
stages = ['After Sowing','Emerging','Stem elongation','Flowering','Grain filling','Ripening']
dfyield = pd.read_csv('Field_information_have_DrillingDate.csv',index_col=0).reset_index(drop=True)
# dfyield['filename'] = dfyield['CTFieldID'].astype(str)+'_'+dfyield['Cropping_years'].astype(str)+'.csv'
# dfcoff = pd.read_csv('/Users/liyunan/Data/03Winter_wheat_growth_NDVI/coefficientPrediction/coefficient.csv',index_col=0)
# dfyield = dfyield.merge(dfcoff, on= 'filename', how= 'left')

for s in stages:
    values = []
    for i in range(len(dfyield)):
        CFT = dfyield['CTFieldID'][i]
        year = dfyield['Cropping_years'][i]
        filename = str(CFT)+'_'+str(year)+'.csv'
        dfTsum = pd.read_csv('../03Winter_wheat_growth_NDVI/Tsum/' + filename, index_col=0)
        DrillingDate = dfyield['DrillingDate'][i]

        datelist = dfTsum[dfTsum['Stage'] == s].Date.tolist()
        #         print(len(datelist))
        if len(datelist) >= 1:
            startdate, enddate = StagesDay(datelist)
            x1 = days(DrillingDate, startdate)
            x2 = days(DrillingDate, enddate)
            inter = intergral(dfyield, i, x1, x2)

            values.append(inter)
        else:
            values.append(None)
    dfyield[s + '_intergral'] = values
print(dfyield)
dfyield.to_csv('Field_information_have_DrillingDate.csv')