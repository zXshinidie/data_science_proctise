import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

def read_csv(file_path)->pd.DataFrame:
    df = pd.read_csv(file_path)
    print(df.head(10))
    return df

def rolling_mean(df:pd.DataFrame)->pd.DataFrame:
    df_roll=df.copy()
    # roolling 移动均值
    return df_roll.rolling(window=10).mean()

def shift(df:pd.DataFrame)->pd.DataFrame:
    # 数据预测
    df_shift=df.copy()
    return df_shift.shift(1)

if __name__ == '__main__':
    file_path = r"F:\QJRX\江陵数据\江陵电厂长期数据\采样间隔1hr_6months\ALL_1hours_half_years - 2025十月01 0000 to 2026四月01  0000 @1 Hr.csv"
    df = read_csv(file_path)
    print(df.columns)
    print(df['10MKA72CT312.OUT.Sample'])
