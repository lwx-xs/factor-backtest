import numpy as np
import pandas as pd
import tushare as ts
import time, random
import os
# 使用tushare获取数据，一次6000行，规模因子对应"total_mv","circ_mv",；价值因子对应"pb",；
# 换手率因子对应"turnover_rate","turnover_rate_f",；盈利因子对应"pb/ps","pb/ps_ttm",；动量因子需计算收益率；

# 初始化pro接口
token = os.environ["TUSHARE_TOKEN"]
pro = ts.pro_api(token)

# 拉取数据，按天拉取，然后合并
stock = []
dates = pd.date_range(start = '20000101', end = '20261225', freq = 'B')
for date in dates:
    time.sleep(0.4 + random.uniform(0, 0.15))
    df = pro.daily_basic(**{
      "ts_code": "",
      "trade_date": date.strftime("%Y%m%d"),
      "start_date": "",
      "end_date": "",
      "limit": "",
      "offset": ""
      }, fields=[
      "ts_code",
      "trade_date",
      "close",
      "turnover_rate",
      "turnover_rate_f",
      "pe",
      "pe_ttm",
      "pb",
      "total_mv",
      "circ_mv",
      "limit_status"
      ])
    if df.empty:
        continue
    else:
        # 设置日期数据
        df['date'] = pd.to_datetime(df['trade_date'])
        df = df.drop('trade_date',axis =1)
        df = df.set_index(['date','ts_code'])
        stock.append(df)
stock_data = pd.concat(stock)
stock_data.to_csv('data/stock_data.csv',na_rep = 'null')
