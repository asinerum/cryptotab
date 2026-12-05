import numpy as np

## tabular data: rows:=variables, cols:=observations
## for example: [A_daily_prices[], B_daily_prices[]]

class Tab:
  def __init__(self, data: list[list], decimals: int=5):
    self.data = data.copy()
    self.decimals = decimals
  def cov0(self, bias: bool=False) -> list: ## pure python with no number adjustment
    data = self.data
    n_vars = len(data) ## data.rows
    n_obs = len(data[0]) ## data.cols
    means = [sum(var) / n_obs for var in data]
    matrix = [[0.0] * n_vars for _ in range(n_vars)]
    for i in range(n_vars):
      for j in range(i, n_vars):
        cov = sum((data[i][k] - means[i]) * (data[j][k] - means[j]) for k in range(n_obs)) / (n_obs - (1 if not bias else 0))
        matrix[i][j] = cov
        matrix[j][i] = cov  ## symmetric cov
    return matrix
  def cov(self, bias: bool=False) -> list: ## using numpy
    return np.cov(np.array(self.data), bias=bias).tolist()
  def mean(self, axis: int=1) -> list: ## default mean on rows
    return np.mean(self.data, axis=axis).tolist() ## axis=0 for mean on columns
  def round(self, data=None, decimals: int=-1) -> list: ## for data printing
    if data is None: data = self.data
    if decimals < 0: decimals = self.decimals
    return np.round(data, decimals=decimals).tolist()

class Frame:
  import pandas as pd
  def __init__(self, data: list[list]):
    self.df = self.pd.DataFrame(list(row) for row in zip(*data))
  def diff(self, fillna: any=None, colabs: str="abs_change", colpct: str="pct_change"):
    df = self.df.copy()
    for i in range(len(df.columns)):
      df[f"{colabs}_{i}"] = df[i].diff()
      df[f"{colpct}_{i}"] = df[i].pct_change() * 100
    if fillna is not None: df = df.fillna(fillna)
    return df
  def getdiff(self, fillna: any=None): ## income
    df = self.diff(fillna=fillna)
    df = df.drop(columns=df.columns[:len(self.df.columns)])
    return df
  def avgdiff(self, skip: int=1) -> tuple: ## skip first row at default
    df = self.getdiff(fillna=0)
    return df, df.iloc[skip:].mean()
  def diffdev(self, skip: int=1): ## income surplus
    df, means = self.avgdiff(skip=skip)
    for col in df.columns:
      df[f"dev_{col}"] = df[col] - means[col]
    df = df.drop(columns=df.columns[:len(self.df.columns) * 2])
    return df.iloc[skip:]
