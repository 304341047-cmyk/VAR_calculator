import numpy as np
import pandas as pd
import datetime as dt
import matplotlib.pyplot as plt
from scipy.stats import norm
import math
import seaborn as sns

# 创建数据时间范围
year = 3
endDate = dt.datetime.now()
startDate = endDate - dt.timedelta(days= year *365)

# 创建证券的tickers 股指、债券、黄金、商品、外汇
tickers = ['SP500','DEXCHUS','DEXUSEU']

# 创建ClosePrice_df
ClosePrice_df = pd.DataFrame()
ClosePrice_df = pd.read_csv('D:/高金/2025FALL/FRM/HW/test.csv')
ClosePrice_df = ClosePrice_df.set_index('observation_date')

# 线性插值
ClosePrice_df = ClosePrice_df.interpolate()
LogReturn = np.log(ClosePrice_df/ClosePrice_df.shift(1)).dropna()
# ClosePrice_df.to_csv('D:/高金/2025FALL/FRM/HW/test_interpolate.csv',index=False)

# 计算组合协方差
Portfolio_Cov = LogReturn.cov()
# 创建组合（设置组合权重） 设置(X)天的VaR 设置置信水平
Portfolio = 1000000
tickers_weight = 1/len(tickers)
Portfolio_Weights = pd.Series({ticker:tickers_weight for ticker in tickers})
days = 10
Confidence_Interval = 0.99

###################################历史模拟设置############################################
def Hist_VaR(PortValue,logreturn,weights:pd.Series,days,Confidence_Interval):
    # 每日的组合收益率计算
    LogReturn2 = logreturn.mul(pd.Series(weights),axis = 1)
    PortfolioLogReturn = LogReturn2.sum(axis = 1)

    PortfolioRollingReturn = PortfolioLogReturn.rolling(window = days).sum()
    PortfolioRollingReturn = PortfolioRollingReturn.dropna()
    PortfolioReturn = PortValue * (np.exp(PortfolioRollingReturn) - 1)

    # 通过np.percentile计算VaR值
    Hist_VaR = PortValue * (math.exp(np.percentile(PortfolioRollingReturn,100-Confidence_Interval*100)) -1)
    print(Hist_VaR)
    plot_VaR(PortfolioReturn,days,Confidence_Interval,Hist_VaR)
    return Hist_VaR
###################################参数法模拟设置########################################
def Para_VaR(PortValue,logreturn,weights:pd.Series,days,Confidence_Interval):
    # 计算组合收益率  （假设组合期望收益率以历史数据得到）计算组合标准差
    PortExpReturn = np.sum(weights * logreturn.mean())
    PortStv = weights.T @ Portfolio_Cov @ weights
    PortStv = np.sqrt(PortStv)
    Z_score = norm.ppf(Confidence_Interval)
    Para_VaR =  PortValue * (np.exp(PortExpReturn * days - Z_score * PortStv * np.sqrt(days))-1)
    print(Para_VaR)
    return Para_VaR
###################################蒙特卡洛模拟设置########################################

SimulationTimes = 100000
SimulationResult = []

# 计算组合收益率  （假设组合期望收益率以历史数据得到）计算组合标准差
PortExpReturn = np.sum(Portfolio_Weights * LogReturn.mean())
PortStv = Portfolio_Weights.T @ Portfolio_Cov @ Portfolio_Weights
PortStv = np.sqrt(PortStv)

# 创建一个公式，可以返回一次蒙特卡洛模拟下，组合在X天后的损益情况
def Portfolio_PL(PortSize,PortExpReturn,PortStv,days):
    PortfolioValue = PortSize
    for day in range(days):
        Z_Score = np.random.normal(0,1)
        PortfolioValue = PortfolioValue * np.exp(PortExpReturn + Z_Score * PortStv)
    
    return PortfolioValue - PortSize

for i in range(SimulationTimes):
    pnl = Portfolio_PL(Portfolio,PortExpReturn,PortStv,days)
    SimulationResult.append(pnl)

# 通过np.percentile计算VaR值
MC_VaR = np.percentile(SimulationResult,100-Confidence_Interval*100)
print(MC_VaR)

#############################################画图###############################################
def plot_VaR(Results,days,CI,VaR):
    plt.rcParams['font.sans-serif'] = ['SimHei']
    plt.rcParams['axes.unicode_minus'] = False
    sns.histplot(Results,kde=True,color='blue')
    plt.xlabel(f'{days}天组合损益')
    plt.ylabel('频率/出现次数')
    plt.title(f'组合{days}天损益分布情况')
    line = plt.axvline(x = VaR,color = 'r',linestyle = '--',linewidth = 2)
    # plt.text(VaR,80,f'在{CI:.0%}置信水平下的VaR',rotation = 90,va = 'center') 
    # plt.legend()
    plt.show()

plot_VaR(SimulationResult,days,Confidence_Interval,MC_VaR)
