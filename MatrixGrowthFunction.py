from filefilder import finder
import pandas as pd
import numpy as np
from Matrix import Matrix
from sklearn.metrics import mean_squared_error
import math
from datetime import datetime
resultdir =  './Matrix/'
finder().makedir(resultdir)
corrtable = pd.read_csv('CorrelationTable.csv',index_col=0)
HighReColumns = corrtable[corrtable['Yield']>=0.4]['index'].to_list()
result = pd.read_csv('Yield_with_Computing_parameters.csv',index_col = 0)
df = result[HighReColumns+['Yield']]
df = df.dropna().reset_index(drop = True)
# print(df.columns)
y = np.array(df['Yield'])
MSEresult =  pd.DataFrame()
roundindex = []
for n in range(1,21):
    roundindex.append('Round'+str(n))
MSEresult['RoundIndex'] = roundindex
for p in HighReColumns:
    X = np.array(df[p])
    result = pd.DataFrame()
    pvalue = []
    for n in range(1,21):
        matrixresult = Matrix(n, X, y)
        y_pred = matrixresult.y_pred
        result['Round'+str(n)] = y_pred

        MSE = mean_squared_error(y, y_pred)
        pvalue.append(MSE)
    result.to_csv(resultdir +p+'.csv')
    MSEresult[p] = pvalue
MSEresult.to_csv(resultdir +'MSE'+'.csv')