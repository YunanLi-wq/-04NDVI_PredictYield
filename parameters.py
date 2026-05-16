
import pandas as pd

# yieldtable = pd.read_csv('Field_has_cofficient_yield.csv',index_col=0)



# print(coefficient[~coefficient['filename'].isin(filelist)])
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
def typeid(clay, sand, silt):
    if sand >= 85 and (silt + (1.5 * clay)) <= 15:
        return "sand"

    elif (sand >= 85 and sand <= 90 and ((silt + (1.5 * clay)) >= 15)) or (
            sand >= 70 and sand <= 85 and ((silt + (2 * clay)) <= 30)):
        return "loamy sand"
    elif (clay <= 20 and (sand >= 52 and ((silt + (2 * clay)) > 30))) or (
            clay < 7 and silt < 50 and sand >= 43 and sand <= 52):
        return "sandy loam"
    elif (clay >= 7 and clay <= 27 and silt >= 28 and silt <= 50 and sand < 52):
        return "loam"
    elif (silt >= 50 and clay >= 12 and clay <= 27) or (silt >= 50 and silt <= 80 and clay <= 12):
        return "silt loam"
    elif (silt >= 80 and clay < 12):
        return "silt"
    elif (clay >= 20 and clay <= 35 and silt < 28 and sand >= 45):
        return "sandy clay loam"
    elif (clay >= 27 and clay <= 40 and sand >= 20 and sand <= 45):
        return "clay loam"
    elif (clay >= 27 and clay <= 40 and sand < 20):
        return "silty clay loam"
    elif (clay >= 35 and sand >= 45):
        return "sandy clay"
    elif (clay >= 40 and silt >= 40):
        return "silty clay"
    elif (clay >= 40 and sand < 45 and silt <= 40):
        return "clay"