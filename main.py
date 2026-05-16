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
resultdir = './Round2Result/'
finder().makedir(resultdir)

models = ['make_pipeline(StandardScaler(), SVR(C=1.0, epsilon=0.2))',
          'RandomForestRegressor(max_depth=10, random_state=0)',
          'GradientBoostingRegressor(random_state=0)',
          'AdaBoostRegressor(random_state=0, n_estimators=100)',
          'HistGradientBoostingRegressor(random_state=0)']


def MLmodels(df):
    train, test = train_test_split(df, test_size=0.2, random_state=91)
    Xtrain = train[HighReColumns]
    Xtest = test[HighReColumns]
    Ytrain = train['Yield']
    Ytest = test['Yield']
    X = np.array(Xtrain)
    y = np.array(Ytrain)
    Xtest = np.array(Xtest)
    ytest = np.array(Ytest)

    trainRMSE = []
    testRMSE = []
    trainR2 = []
    testR2 = []

    for m in models:
        print('------------------', m, '---------')
        regr = eval(m)
        regr.fit(X, y)
        print('Train score', regr.score(X, y))
        trainR2.append(regr.score(X, y))
        print('test score', regr.score(Xtest, ytest))
        testR2.append(regr.score(Xtest, ytest))
        y_pre = regr.predict(X)
        mse = sklearn.metrics.mean_squared_error(y, y_pre)
        rmse = math.sqrt(mse)
        trainRMSE.append(rmse)
        print("train RMSE", rmse)

        y_pre = regr.predict(Xtest)
        mse = sklearn.metrics.mean_squared_error(ytest, y_pre)
        rmse = math.sqrt(mse)
        testRMSE.append(rmse)
        print("test RMSE", rmse)
    ourdf = {'Models': models,'trainRMSE': trainRMSE, 'trainR2': trainR2, 'testRMSE': testRMSE, 'testR2': testR2}
    ourdf = pd.DataFrame(ourdf)
    return ourdf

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

        y = np.log(y)
        A_calculated, residuals, _, _ = np.linalg.lstsq(X, y, rcond=None)
        y_pred = np.dot(X, A_calculated)

        y = np.exp(y)
        y_pred = np.exp(y_pred)

        y = np.nan_to_num(y)
        y_pred = np.nan_to_num(y_pred)

        mse = mean_squared_error(y,y_pred)
        rmse = math.sqrt(mse)
        trainRMSE.append(rmse)
        # print("Our model train RMSE", rmse)
        r2 = r2_score(y,y_pred)
        trainR2.append(r2)
        # print('R-square train :', r2_score(y, y_pred) )
        ## test result
        y_pred = np.dot(Xtest, A_calculated)
        y_pred = np.exp(y_pred)

        ytest = np.nan_to_num(ytest)
        y_pred = np.nan_to_num(y_pred)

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



summary = pd.read_csv('Have_Yield_Drilling.csv',index_col=0)
corrtable = pd.read_csv('CorrelativeSentinel.csv',index_col=0)
corrtable2 = pd.read_csv('CorrelationWeather.csv',index_col=0)


for sentinelThreshold in range(1, 0, -1):
    HighReColumns = corrtable[corrtable['Yield'].abs()>=(sentinelThreshold/10)]['index'].tolist()
    for weatherThreshold in range(1,0,-1):
        HighReColumns2 = corrtable2[corrtable2['Yield'].abs()>=(weatherThreshold/10)]['index'].tolist()

        HighReColumns = HighReColumns+HighReColumns2
        for i in range(1,2):
            summary1 = summary[~summary['SoilType'].isna()]
            # summary1 = summary1[summary1['Yield']<20]
            df = summary1[HighReColumns+['Yield']]
            ############# +['SoilType', 'Height', 'HeightDifference']
            # print(HighReColumns)
            df = df.dropna().reset_index(drop = True)
            print(len(df), df['Yield'].max(),df['Yield'].min())

            finaldf = MLmodels(df)
            print(finaldf)
            # finaldf.to_csv(resultdir+'NOSoilType'+'RemoveOutliers'+'ML.csv')
            # finaldf.to_csv(resultdir+'MLSentinel'+str(sentinelThreshold)+'Weather'+str(weatherThreshold)+'Result.csv')
            #
            # finaldf = ourModel(df)
            # # finaldf.to_csv(resultdir + 'NOSoilType'+'RemoveOutliers'+'Model.csv')
            # finaldf.to_csv(resultdir+'Sentinel'+str(sentinelThreshold)+'Weather'+str(weatherThreshold)+'Result.csv')