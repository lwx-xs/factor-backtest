import numpy as np
import pandas as pd
import baostock as bs
import tushare as ts
import akshare as ak
import datetime as dt
import os, random, time


# # 导入数据
# stock_data = pd.read_csv('data/stock_data.csv')
# stock_data['date'] = pd.to_datetime(stock_data['date'])
# stock_data = stock_data.set_index(['date','ts_code'])
# stock_data = (stock_data.reorder_levels(['ts_code','date'])).sort_index()
# # print(stock_data.head())


# # 确定所有股票列表
# stock_close = stock_data['close'] # 注意，后面重命名了一个stock_close，这里结果和最开始不一样了。
# stock_close.to_csv('data/stock_close.csv',na_rep="null")
# # 初始化接口
# token = os.environ["TUSHARE_TOKEN"]
# pro = ts.pro_api(token)


# # 股票数据要包括上市交易所，板块，行业，上市日期，退市日期（不需要，退市后tushare没有数据）
# poor = pd.read_csv('data/stock_close.csv') # 注意，后面重命名了一个poor，这里结果和最开始不一样了
# gongsi = poor['ts_code'].unique()
# # print(gongsi[:5])
# # 将股票数据poor的日期和code设为指标方便后续对齐拼接
# poor['date'] = pd.to_datetime(poor['date'])
# poor = poor.set_index(['ts_code','date'])
# # print(poor.index.get_level_values('date'))

# # 拉取数据，按公司拉取
# jys = {}
# bankuai = {}
# hangye = {}
# ssdate = {}
# cishu = 0
# for code in gongsi:
#     time.sleep(0.4+random.uniform(0, 0.15))
#     data = pro.stock_basic(**{'ts_code' : code,}, fields =['exchange','market','industry','list_date'])
#     if data.empty:
#         data = pro.stock_basic(**{'ts_code' : code,'list_status':'D'}, fields =['exchange','market','industry','list_date'])
#     if data.empty:
#         data = pro.stock_basic(**{'ts_code' : code,'list_status':'P'}, fields =['exchange','market','industry','list_date'])
#     if data.empty:
#         data = pro.stock_basic(**{'ts_code' : code,'list_status':'G'}, fields =['exchange','market','industry','list_date'])
#     if data.empty:
#         data = pro.stock_basic(**{'ts_code' : code,'list_status':'UN'}, fields =['exchange','market','industry','list_date'])
#     if data.empty:
#         data = pd.DataFrame([np.nan]*4,index= ['exchange','market','industry','list_date']).T
#     jys[code]= data.loc[0,'exchange']
#     bankuai[code] = data.loc[0,'market']
#     hangye[code] = data.loc[0,'industry']
#     ssdate[code] = data.loc[0,'list_date']
#     cishu +=1
#     print(cishu)
# poor_0 = poor.reset_index(['ts_code','date'])
# poor_0['code'] = poor_0['ts_code']
# poor_1 = (poor_0.set_index(['ts_code','date']))['code']
# poor['exchange'] = poor_1.map(jys)
# poor['market'] = poor_1.map(bankuai)
# poor['industry'] = poor_1.map(hangye)
# poor['list_date'] = poor_1.map(ssdate)
# print(poor.iloc[:5])
# poor.to_csv('data/poor.csv')


# # 确定股票池
# # 确定没有数据的股票是不是重组
# poor = pd.read_csv('data/poor.csv')
# poor['date'] = pd.to_datetime(poor['date'])
# poor = poor.set_index(['ts_code','date'])
# df_poor = poor[poor['exchange'].isna()]
# df_stock = poor[poor['exchange'].notna()]
# # print((df_poor.index.get_level_values('ts_code')).unique()) # 确定共3支股票重组，000022SZ \to 001872.SZ,000043.SZ \to 001914.SZ,300114.SZ \to 302132.SZ

# # 去除重组的多余数据
# poor = poor[poor['exchange'].notna()]
# poor = poor[['exchange','market','industry','list_date']]
# poor.to_csv('data/poor.csv',na_rep = 'null')
# stock_data = pd.read_csv('data/stock_data.csv')
# stock_data['date'] = pd.to_datetime(stock_data['date'])
# stock_data = stock_data.set_index(['date','ts_code'])
# stock_data = (stock_data.reorder_levels(['ts_code','date'])).sort_index()
# stock_data = stock_data.reindex(df_stock.index)
# stock_data.to_csv('data/stock_data.csv',na_rep = 'null') 

# # 数据分离"turnover_rate","turnover_rate_f","pe","pe_ttm","pb","total_mv","circ_mv","limit_status"
# stock_data = pd.read_csv('data/stock_data.csv')
# stock_data['date'] = pd.to_datetime(stock_data['date'])
# stock_data = stock_data.set_index(['date','ts_code'])
# stock_data = (stock_data.reorder_levels(['ts_code','date'])).sort_index()
# # 规模因子
# stock_mv = stock_data[['total_mv','circ_mv']]
# stock_mv.to_csv('data/stock_mv.csv',na_rep= 'null')
# # 价值因子
# stock_value = stock_data[['pb','limit_status']]
# stock_value.to_csv('data/stock_value.csv',na_rep ='null')
# # 动量因子
# stock_close = stock_data[['close','limit_status']]
# stock_close.to_csv('data/stock_close.csv',na_rep='null')
# # 换手率因子
# stock_hsl = stock_data[['turnover_rate','turnover_rate_f','limit_status']]
# stock_hsl.to_csv('data/stock_hsl.csv',na_rep="null")
# # 盈利因子
# stock_ROE = stock_data[['pb','pe','pe_ttm','limit_status']]
# stock_ROE.to_csv('data/stock_ROE.csv',na_rep='null')


# 清理st股，次新股，
# poor = pd.read_csv('data/stock_close.csv') 
# gongsi = poor['ts_code'].unique()
# # 使用baostock获取st股，合并时要记得取交
# stock_st = []
# code_queshi = []
# cishu = 0
# bs.login()
# for code in gongsi:
#     time.sleep(0.9+random.uniform(0,0.15))
#     code_1 = code[:6]
#     code_2 = code[-2:]
#     code_3 = f"{code_2}.{code_1}"
#     # 获取数据，结果为QueryResult对象
#     rs = bs.query_history_k_data_plus(
#     code_3,
#     "date,isST,code",
#     start_date="2000-01-01", end_date="2026-12-24",
#     frequency="d", adjustflag="3",
#     )
#     # 将QueryResult对象转为DataFrame
#     rows = []
#     while rs.error_code == "0" and rs.next():
#         rows.append(rs.get_row_data())
#     df = pd.DataFrame(rows, columns=rs.fields)
#     if df.empty:
#         code_queshi.append(code)
#         continue
#     df["isST"] = df["isST"].astype(int)
#     bscode_0 = df.iloc[0,2]
#     bscode_1 = (bscode_0[:2]).upper()
#     bscode_2 = bscode_0[-6:]
#     bscode = f"{bscode_2}.{bscode_1}"
#     df['ts_code'] = pd.Series([bscode]*6538)
#     df["date"] = pd.to_datetime(df['date'])
#     df = (df.set_index(['ts_code','date'])).sort_index()
#     stock_st.append(df['isST'])
#     cishu +=1
#     print(cishu)
# bs.logout()
# print(code_queshi)
# st_stock = pd.concat(stock_st)
# st_stock.to_csv('data/st_stock.csv',na_rep = 'null')
# 将baostock数据缺失的股票代码贮存起来
# filename = 'data/code_queshi'
# with open(filename, 'w', newline='', encoding='utf-8-sig') as f:
#     writer = csv.writer(f)
#     # 写入单行
#     writer.writerow(code_queshi)

# 处理baostock缺失的北交所数据，以及删除833874.BJ,833994.BJ的数据（二者重新在别的板块上市）
# 舍弃833874.BJ,833994.BJ在北交所时期的数据，因为tushare缺失这部分数据
# 处理其余数据
# # 初始化接口
# token = os.environ["TUSHARE_TOKEN"]
# pro = ts.pro_api(token)
# queshi = pd.read_csv('data/code_queshi.csv',header = None)
# queshi = queshi.iloc[0,:]
# queshi = queshi.tolist()
# queshi.remove('833874.BJ')
# queshi.remove('833994.BJ')
# df_queshi = []
# for code in queshi:
#     time.sleep(0.3+random.uniform(0,0.1))
#     df = pro.namechange(ts_code=code, fields='ts_code,start_date,end_date,change_reason')
#     datetime_0 = pro.trade_cal(start_date = '20000101', end_date = '20261225')
#     datetime_1 = datetime_0[datetime_0['is_open'] == 1]
#     datetime_2 = datetime_1['cal_date']
#     shu = len(datetime_2)
#     if any(qingkuang in df['change_reason'].tolist() for qingkuang in ['ST','*ST','退市整理期']):
#         length = len(df['change_reason'])
#         df.loc[0,'end_date'] = '20261225'
#         df.loc[length-1,'start_date'] = '20000101'
#         df_st_list = []
#         for i in range(0,length):
#             stdatetime_i_0 = pro.trade_cal(start_date=df.loc[i,'start_date'],end_date= df.loc[i,'end_date'])
#             stdatetime_i_1 = stdatetime_i_0[stdatetime_i_0['is_open'] == 1]
#             stdatetime_i_2 = stdatetime_i_1['cal_date']
#             length_i = len(stdatetime_i_2)
#             if any(qingkuang == df.loc[i,'change_reason'] for qingkuang in ['ST','*ST','退市整理期']):
#                 df_st_i = pd.DataFrame(np.array([[code]*length_i,stdatetime_i_2,[1]*length_i]),index = ['ts_code','date','isST']).T
#                 df_st_i = df_st_i.set_index(['ts_code','date'])
#             else:
#                 df_st_i = pd.DataFrame(np.array([[code]*length_i,stdatetime_i_2,[0]*length_i]),index = ['ts_code','date','isST']).T
#                 df_st_i = df_st_i.set_index(['ts_code','date'])
#             df_st_list.append(df_st_i)
#         df_st = pd.concat(df_st_list)
#         df_queshi.append(df_st)  
#         continue
#     elif code == '688815.SH':
#         df['isST'] = 0
#         df['date'] = '20261225'
#         df = df.set_index(['ts_code','date'])
#         df_ipo = df['isST']
#         df_queshi.append(df_ipo)
#         continue
#     else:
#         df_nost = pd.DataFrame(np.array([[code]*shu,datetime_2,[0]*shu]),index = ['ts_code','date','isST']).T
#         df_nost = df_nost.set_index(['ts_code','date'])
#         df_queshi.append(df_nost)
# queshi_st = (pd.concat(df_queshi)).sort_index()
# queshi_st.to_csv('data/queshi_st.csv',na_rep = 'null')

# # st数据合并，和股票池合并，取交集，消除不必要的日期，以及833874.BJ,833994.BJ两支股票
# queshi_st = pd.read_csv('data/queshi_st.csv')
# queshi_st['date'] = pd.to_datetime(queshi_st['date'].astype(str))
# queshi_st =queshi_st.set_index(['ts_code','date'])
# st_stock = pd.read_csv('data/st_stock.csv')
# st_stock['date'] = pd.to_datetime(st_stock['date'])
# st_stock = st_stock.set_index(['ts_code','date'])
# st_stock_1 = pd.concat([st_stock,queshi_st])
# st_stock_1.to_csv('data/stock_isST.csv')

# # 次新股的计算，和公司信息数据合并
# stock_isST = pd.read_csv('data/stock_isST.csv')
# stock_isST['date'] = pd.to_datetime(stock_isST['date'])
# stock_isST = stock_isST.set_index(['ts_code','date'])
# # 判断次新股
# poor_1 = pd.read_csv('data/poor.csv')
# poor_1['date'] = pd.to_datetime(poor_1['date'])
# poor_1 = poor_1.set_index(['ts_code','date'])
# poor_1['list_date'] = poor_1['list_date'].astype('Int64')
# poor_1['list_date'] = poor_1['list_date'].astype('str')
# poor_1['list_date'] = pd.to_datetime(poor_1['list_date'])
# poor_1['trade_date'] = poor_1.index.get_level_values('date')
# def isnew_function(data):
#     data = data.tolist()
#     if (data[-1]-data[-2]).days < 252:
#         return 1
#     else:
#         return 0
# poor_1['isnew'] = poor_1.apply(isnew_function,axis='columns')
# # 合并
# poor = pd.concat([poor_1,stock_isST],axis='columns',join='inner')
# print(poor.loc[pd.IndexSlice[['920000.BJ','920090.BJ'],:],:])
# poor = poor[['exchange','market','industry','isnew','isST']]
# poor.to_csv('data/poor.csv')


# # 计算复权后的结果，按公司收集数据，应该使用复权因子，复权数据有些是缺失的，注意6000行限制
# # 初始化接口
# token = os.environ["TUSHARE_TOKEN"]
# pro = ts.pro_api(token)

# poor = pd.read_csv('data/stock_close.csv') # 注意，后面重命名了一个poor，这里结果和最开始不一样了
# gongsi = poor['ts_code'].unique()
# # print('000001.SZ' in gongsi)
# hfq = []
# cishu = 0
# for code in gongsi:
#     time.sleep(0.3+random.uniform(0, 0.15))
#     df_1 = pro.adj_factor(ts_code=code, start_date= '20000101',end_date ='20091231')
#     df_2 = pro.adj_factor(ts_code=code, start_date= '20100101',end_date ='20261225')
#     df_1['date'] = pd.to_datetime(df_1['trade_date'])
#     df_2['date'] = pd.to_datetime(df_2['trade_date'])
#     df_1 = (df_1.set_index(['ts_code','date'])).sort_index()
#     df_2 = (df_2.set_index(['ts_code','date'])).sort_index()
#     df = pd.concat([df_1,df_2]).sort_index()
#     hfq.append(df['adj_factor'])
#     cishu += 1
#     print(cishu)
# close_hfq = pd.concat(hfq)
# stock_close = pd.read_csv('data/stock_close.csv')
# stock_close['date'] = pd.to_datetime(stock_close['date'])
# stock_close = stock_close.set_index(['ts_code','date'])
# stock_close['hfq'] = close_hfq
# stock_close['close_hfq'] = stock_close['close']*stock_close['hfq']
# stock_close_hfq = stock_close[['close_hfq','limit_status']]
# stock_close_hfq.to_csv('data/stock_close_hfq.csv')


# # 一字涨停、跌停股
# stock_close_hfq_1 = pd.read_csv('data/stock_close_hfq.csv')
# stock_close_hfq_1['date'] = pd.to_datetime(stock_close_hfq_1['date'])
# stock_close_hfq_1 = stock_close_hfq_1.set_index(['ts_code','date'])
# stock_close_hfq_1['close_hfq'] = stock_close_hfq_1['close_hfq'].round(4)
# def isex_function(data):
#     if data in [3,6]:
#         return 1
#     else:
#         return 0
# stock_close_hfq_1['isEX'] = stock_close_hfq_1['limit_status'].apply(isex_function)
# # 合并数据，取交集，去除不必要日期、代码的数据
# poor_1 = pd.read_csv('data/poor.csv')
# poor_1['date'] = pd.to_datetime(poor_1['date'])
# poor_1 = poor_1.set_index(['ts_code','date'])
# temporary = pd.concat([poor_1,stock_close_hfq_1],join='inner',axis='columns')
# stock_close_hfq = temporary[['close_hfq','exchange','market','industry','isnew','isST','isEX']]
# poor = temporary[['exchange','market','industry','isnew','isST','isEX']]
# stock_close_hfq.to_csv('data/stock_close_hfq.csv')
# poor.to_csv('data/poor.csv')


# # 计算收益率
# stock_close_hfq = pd.read_csv('data/stock_close_hfq.csv')
# stock_close_hfq['date'] = pd.to_datetime(stock_close_hfq['date'])
# stock_close_hfq = stock_close_hfq.set_index(['ts_code','date'])
# def close_yield(data):
#     if len(data)<1:
#         return np.nan
#     else:
#         return data.pct_change()
# temporary = (stock_close_hfq.groupby(level='ts_code')['close_hfq']).apply(close_yield)
# temporary = temporary.droplevel(0)
# stock_close_hfq['yield'] = temporary.round(4)
# stock_close_hfq = stock_close_hfq[['yield','close_hfq','exchange','market','industry','isnew','isST','isEX']]

# # 数据调整，注意不同板块、交易所的限制
# def isnormal(data):
#     t = data.name[1]
#     s = dt.datetime(2026,7,6)
#     h = (t-s).days
#     data = data.tolist()
#     if data[3] == '北交所' and data[0] >= 0.3:
#         return 1
#     elif data[3] == '科创版' and data[0] >= 0.2:
#         return 1
#     elif data[3] == '创业版' and data[0] >= 0.2:
#         return 1
#     elif data[3] == '主板' and data[-2] == 0 and data[0] >= 0.1:
#         return 1
#     elif data[3] == '主板' and data[-2] == 1 and data[0] >= 0.1 and h >= 0:
#         return 1
#     elif data[3] == '主板' and data[-2] == 1 and data[0] >= 0.05 and h <0:
#         return 1
#     else:
#         return 0
# stock_close_hfq['isnormal'] = stock_close_hfq.apply(isnormal, axis = 'columns')
# stock_close_hfq.to_csv('data/stock_close_hfq.csv')


# # 整合数据
# stock_close_hfq = pd.read_csv('data/stock_close_hfq.csv')
# stock_close_hfq['date'] = pd.to_datetime(stock_close_hfq['date'])
# stock_close_hfq = stock_close_hfq.set_index(['ts_code', 'date'])
# temporary = stock_close_hfq[['close_hfq', 'exchange', 'market', 'industry', 'isnew', 'isST','isEX', 'isnormal']]
# temporary_1 = stock_close_hfq[['exchange', 'market', 'industry', 'isnew', 'isST','isEX', 'isnormal']]
# print(temporary_1)
# # 规模因子
# stock_mv = pd.read_csv('data/stock_mv.csv')
# stock_mv['date'] = pd.to_datetime(stock_mv['date'])
# stock_mv = stock_mv.set_index(['ts_code', 'date'])
# stock_mv_1 = pd.concat([stock_mv,temporary_1],axis = 'columns', join='inner')
# stock_mv_1.to_csv('data/stock_mv.csv',na_rep= 'null')
# # 价值因子
# stock_value = pd.read_csv('data/stock_value.csv')
# stock_value['date'] = pd.to_datetime(stock_value['date'])
# stock_value = stock_value.set_index(['ts_code', 'date'])
# print(stock_value)
# stock_value = stock_value.drop('limit_status',axis =1)
# stock_value_1 = pd.concat([stock_value,temporary_1],axis = 'columns', join='inner')
# stock_value_1.to_csv('data/stock_value.csv',na_rep ='null')
# # 动量因子
# temporary.to_csv('data/premomentum.csv',na_rep='null')
# # 换手率因子
# stock_hsl = pd.read_csv('data/stock_hsl.csv')
# stock_hsl['date'] = pd.to_datetime(stock_hsl['date'])
# stock_hsl = stock_hsl.set_index(['ts_code', 'date'])
# stock_hsl = stock_hsl.drop('limit_status',axis= 1)
# stock_hsl_1 = pd.concat([stock_hsl,temporary_1],axis = 'columns', join='inner')
# stock_hsl_1.to_csv('data/stock_hsl.csv',na_rep="null")
# # 盈利因子
# stock_ROE = pd.read_csv('data/stock_ROE.csv')
# stock_ROE['date'] = pd.to_datetime(stock_ROE['date'])
# stock_ROE = stock_ROE.set_index(['ts_code', 'date'])
# stock_ROE = stock_ROE.drop('limit_status',axis=1)
# stock_ROE_1 = pd.concat([stock_ROE,temporary_1],axis = 'columns', join='inner')
# stock_ROE_1.to_csv('data/stock_ROE.csv',na_rep='null')


