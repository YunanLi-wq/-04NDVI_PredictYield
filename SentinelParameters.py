import os
import pandas as pd
import warnings
warnings.filterwarnings("ignore")

parameter = ['NDVI','NDMI','GDVI','GVMI','NDRE','EVI','NDII','NMDI','GNDVI']
stages = ['After Sowing','Emerging','Stem elongation','Flowering','Grain filling','Ripening']
deslist = ['25%','50%','75%', 'mean', 'max']
dfyield = pd.read_csv('Field_information_have_DrillingDate.csv',index_col=0).reset_index(drop=True)
def StagesDay(datelist):
    startdate = datelist[0][0:10]
    enddate = datelist[-1][0:10]
    return startdate,enddate
df = pd.read_csv('SentinelParametersValue.csv',index_col=0)
# df['CTFieldID'] = dfyield['CTFieldID']
# df['Cropping_years'] = dfyield['Cropping_years']


for i in range(len(dfyield)):
    print('----------',i)
    dfTsum = pd.read_csv('../03Winter_wheat_growth_NDVI/Tsum/' + dfyield['filename'][i], index_col=0)
    DrillingDate = dfyield['DrillingDate'][i]
    dfexample = pd.read_csv('./Daily/' + dfyield['filename'][i], index_col=0)
    dfexample = dfexample.set_index(['Date'], drop=True)
    for p in parameter:
        for s in stages:
            datelist = dfTsum[dfTsum['Stage'] == s].Date.tolist()
            if len(datelist) >= 1:
                startdate, enddate = StagesDay(datelist)
                for d in deslist:
                    if d != 'mean':
                        df.loc[i,p+'_'+s+'_'+d] =  dfexample[startdate:enddate][p].describe()[d]
                    else:
                        value25 = dfexample[startdate:enddate][p].describe()['25%']
                        value75 = dfexample[startdate:enddate][p].describe()['75%']
                        dftest = dfexample[startdate:enddate]
                        meanvalue = dftest[(dftest[p] >= value25) & (dftest[p] <= value75)][p].mean()
                        df.loc[i,p+'_'+s+'_'+d] = meanvalue

    df.to_csv('SentinelParametersValue.csv')