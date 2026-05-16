import pandas as pd
import numpy as np

def corrfun(result):

    if 'CTFieldID' in result.columns:
        result = result.drop(['CTFieldID'],axis = 1)
    elif 'Cropping_years' in result.columns:
        result = result.drop([ 'Cropping_years'], axis=1)
    elif 'Station_name' in result.columns:
        result = result.drop(['Station_name'], axis=1)

    result = result.dropna(subset=['Yield'])

    corrtable = result.corr('spearman').Yield
    corrtable = pd.DataFrame(corrtable).reset_index()
    corrtable = corrtable[corrtable['index']!='Yield']
    corrtable = corrtable.sort_values(['Yield'],ascending = False)
    return corrtable

result = pd.read_csv('SentinelParametersValue.csv', index_col=0)
result.replace([np.inf, -np.inf], np.nan, inplace=True)
result = result[~result['Yield'].isna()]
corrtable =  corrfun(result)
corrtable.to_csv('CorrelationSentinelRemoveOutliers.csv')