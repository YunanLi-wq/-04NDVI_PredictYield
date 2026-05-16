from sklearn.model_selection import train_test_split

from sklearn.svm import SVR
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor, AdaBoostRegressor, HistGradientBoostingRegressor
from sklearn.metrics import r2_score
from sklearn import preprocessing
import numpy as np

import os
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
from math import e
from scipy.optimize import curve_fit
from filefilder import finder
from sklearn.metrics import mean_squared_error
import math
import sklearn.metrics
import math
import warnings
warnings.filterwarnings("ignore")

resultdir = './Round4Result/'
finder().makedir(resultdir)


def ourModel(df):
    trainRMSE = []
    testRMSE = []
    trainR2 = []
    testR2 = []

    for i in range(100):
        train, test = train_test_split(df, test_size=0.2, random_state=i)
        Xtrain = train[HighReColumns]
        Xtest = test[HighReColumns]
        Ytrain = train['Yield']
        Ytest = test['Yield']
        X = np.array(Xtrain)
        y = np.array(Ytrain)
        Xtest = np.array(Xtest)
        ytest = np.array(Ytest)

        # y = np.log(y)
        A_calculated, residuals, _, _ = np.linalg.lstsq(X, y, rcond=None)
        y_pred1 = np.dot(X, A_calculated)

        # y = np.exp(y)
        y_pred1 = np.exp(y_pred1)

        y = np.nan_to_num(y)
        y_pred1 = np.nan_to_num(y_pred1)

        X2 = train[HighReColumns2]
        X2['Yield1'] = y_pred1


        A_calculated2, residuals, _, _ = np.linalg.lstsq(X2, y, rcond=None)
        y_pred = np.dot(X2, A_calculated2)

        mse = mean_squared_error(y,y_pred)
        rmse = math.sqrt(mse)
        trainRMSE.append(rmse)
        # print("Our model train RMSE", rmse)
        r2 = r2_score(y,y_pred)
        trainR2.append(r2)
        # print('R-square train :', r2_score(y, y_pred) )
        # ytest = np.log(ytest)
        y_pred2 = np.dot(Xtest, A_calculated)
        # ytest = np.exp(ytest)
        y_pred2 = np.exp(y_pred2)

        ytest = np.nan_to_num(ytest)
        y_pred2 = np.nan_to_num(y_pred2)

        Xtest2 = test[HighReColumns2]
        Xtest2['Yield1'] = y_pred2

        y_pred = np.dot(Xtest2, A_calculated2)

        mse = mean_squared_error(ytest,y_pred)
        rmse = math.sqrt(mse)
        testRMSE.append(rmse)
        # print("Our model test RMSE", rmse)
        r2 = r2_score(ytest,y_pred)
        testR2.append(r2)
        # print('R-square test :', r2_score(ytest, y_pred) )
    ourdf = {'trainRMSE': trainRMSE, 'trainR2': trainR2, 'testRMSE': testRMSE, 'testR2': testR2}
    ourdf = pd.DataFrame(ourdf)
    return ourdf

# result = pd.read_csv('Yield_with_Computing_parameters.csv',index_col = 0)
# corrtable = pd.read_csv('CorrelationTable.csv',index_col=0)

# result = pd.read_csv('Field_Weather_yield.csv',index_col=0)
# corrtable = pd.read_csv('weatherCorrelation.csv',index_col=0)
# HighReColumns = corrtable[(corrtable['Yield']>=0.3)|(corrtable['Yield']<=-0.3)]['index'].to_list()
# df = result[HighReColumns+['Yield']]


summary = pd.read_csv('SentinelWeatherMerge.csv',index_col=0)
corrtable = pd.read_csv('CorrelationTable.csv',index_col=0)
corrtable2 = pd.read_csv('weatherCorrelation.csv',index_col=0)


for sentinelThreshold in range(4, -1, -1):
    HighReColumns = corrtable[corrtable['Yield'].abs()>=(sentinelThreshold/10)]['index'].tolist()
    for weatherThreshold in range(4,-1,-1):
        HighReColumns2 = corrtable2[corrtable2['Yield'].abs()>=(weatherThreshold/10)]['index'].tolist()

        # HighReColumns = HighReColumns+HighReColumns2

        df = summary[HighReColumns+HighReColumns2+['Yield']]
        # print(HighReColumns)
        df = df.dropna().reset_index(drop = True)

        # finaldf = MLmodels(df)
        # finaldf.to_csv(resultdir+'MLSentinel'+str(sentinelThreshold)+'Weather'+str(weatherThreshold)+'Result.csv')

        finaldf = ourModel(df)
        finaldf.to_csv(resultdir+'Sentinel'+str(sentinelThreshold)+'Weather'+str(weatherThreshold)+'Result.csv')