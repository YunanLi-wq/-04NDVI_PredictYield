import pandas as pd
import numpy as np
from filefilder import finder
import warnings
warnings.filterwarnings("ignore")

unfullstation = ['Throws Farm','Willand', 'Cowlinge', 'Chelmsford', 'Kintore', 'Berwick', 'Ulceby', 'Teynham', 'Langley', 'Worcester', 'Sittingbourne', 'Louth', 'Ratho', 'Fincham', 'Andover', 'Eglinton', 'Newington', 'Cranbrook', 'Desertmartin', 'Carmyllie', 'Inverurie', 'Horsmonden', 'Sion Mills', 'Churn_Blewbury', 'Chester', 'Colchester', 'Myroe', 'Raveningham', 'Stapleford', 'Hayle', 'Newbury', 'Kelso', 'Lewes', 'Wigtown', 'Onibury', 'Salisbury', 'Pershore']
parameter = ['WindSpeed', 'Rainfall', 'SPLite', 'AirTemperature', 'RelativeHumidity']

dir = '../02weather_data/'
Adcondir = dir+ 'AdconData/'
itersdir = dir+ 'IterisData/'
stationdf = pd.read_csv('Field_Weather_yield.csv', index_col=0)
# threecolumns = ['_avg','_min','_max']
# functionlist = ['sum', 'min','max','mean']
# newcolumnlist = []
# for p in parameter:
#     if p != 'Rainfall':
#         for t in threecolumns:
#             for m in range(1,13):
#                 for f in functionlist:
#                     newcolumnlist.append(p+t+'_'+str(m)+'_'+f)
#     else:
#         for m in range(1, 13):
#             for f in functionlist:
#                 newcolumnlist.append(p + '_' + str(m) + '_' + f)
# print(newcolumnlist)
# for nc in newcolumnlist:
#     stationdf[nc] = np.nan
# print(stationdf.columns)
for i in range(90, len(stationdf)):
# for i in range(89, 90):
    StationName = stationdf['Station_name'][i]
    Year = int(stationdf['Cropping_years'][i])
    for p in parameter:

        df1 = pd.read_csv(Adcondir+p+'/'+StationName+'/'+'Data'+str(Year-1)+'.csv')
        print('----------------', i,Adcondir+p+'/'+StationName,Year)
        listcolumns = df1.columns.tolist()

        print(listcolumns)
        if (Year == 2020) and (StationName in unfullstation):
            df2 = pd.read_csv(itersdir+p+'/'+StationName+'/'+'Data'+str(Year)+'.csv')


        else:
            df2 = pd.read_csv(Adcondir + p + '/' + StationName + '/' + 'Data' + str(Year) + '.csv')
            for column in listcolumns:
                if p in column:
                    if df2[column].dtypes != 'float64':
                        df2 = pd.read_csv(itersdir + p + '/' + StationName + '/' + 'Data' + str(Year) + '.csv')

        df = pd.concat([df1,df2])
        # print(df.columns)


        df['Date'] = pd.to_datetime(df['Date'])
        df['month'] = df['Date'].dt.month
        df = df.set_index(['Date'])
        df = df[str(Year-1)+'-09-01':str(Year)+'-08-31']
        listcolumns.remove('Date')
        if 'Unnamed: 0' in listcolumns:
            listcolumns.remove('Unnamed: 0')
        if 'StationName' in listcolumns:
            listcolumns.remove('StationName')
        if 'Datetime' in listcolumns:
            listcolumns.remove('Datetime')
        # df.set_value('C', 'x', 10)

        dfnew = df[listcolumns + ['month']].groupby(by=['month']).sum()
        columnslist = dfnew.columns.tolist()
        month = dfnew.index.tolist()
        for co in columnslist:
            for m in range(1,13):
                stationdf.loc[i, co+'_'+str(m)+'_sum'] = dfnew[co][m]

        dfnew = df[listcolumns + ['month']].groupby(by=['month']).min()
        for m in range(1,13):
            for co in columnslist:
                stationdf.loc[i, co+'_'+str(m)+'_min'] = dfnew[co][m]

        dfnew = df[listcolumns + ['month']].groupby(by=['month']).max()
        for m in range(1,13):
            for co in columnslist:
                stationdf.loc[i, co+'_'+str(m)+'_max'] = dfnew[co][m]

        dfnew = df[listcolumns+['month']].groupby(by=['month']).mean()
        for m in range(1,13):
            for co in columnslist:
                stationdf.loc[i, co+'_'+str(m)+'_mean'] = dfnew[co][m]

    stationdf.to_csv('Field_Weather_yield.csv')
