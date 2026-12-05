import random
import pandas as pd
import pingouin as pg

from .tab import *

RANDOM_SEED = 1234
SAMPLE_SIZE = 100

are_lists = lambda *args: all([type(x) is list for x in args])
same_size = lambda *args: are_lists(*args) and len(args) and all(len(lst) == len(args[0]) for lst in args)

def multivariate(x: list[float], y: list[float], size: int=SAMPLE_SIZE):
  if not same_size(x, y): return None
  t = Tab([x, y])
  np.random.seed(RANDOM_SEED)
  mean, cov = t.mean(), t.cov()
  return np.random.multivariate_normal(mean, cov, size).T.tolist()

def t_test(x: list[float], y: list[float], size: int=SAMPLE_SIZE):
  r = multivariate(x, y, size=size)
  return pg.ttest(r[0], r[1]) if are_lists(r) else None

def pearson_corr(x: list[float], y: list[float], size: int=SAMPLE_SIZE):
  r = multivariate(x, y, size=size)
  return pg.corr(r[0], r[1]) if are_lists(r) else None

def robust_corr(x: list[float], y: list[float], size: int=SAMPLE_SIZE):
  r = multivariate(x, y, size=size)
  if are_lists(r):
    r[0][0] = random.uniform(0, 10**6)
    return pg.corr(r[0], r[1], method="bicor")
  return None

def pairwise_corr(x: list[float], y: list[float], size: int=SAMPLE_SIZE):
  r = multivariate(x, y, size=size)
  if are_lists(r):
    data = pd.DataFrame({'X': r[0], 'Y': r[1]})
    return pg.pairwise_corr(data, columns=['X', 'Y'], method='pearson')
  return None

def pairwise_t_test(x: list[float], y: list[float], size: int=SAMPLE_SIZE):
  r = multivariate(x, y, size=size)
  if are_lists(r):
    data = pd.DataFrame({'X': r[0], 'Y': r[1]})
    return data.ptests(paired=True, stars=False)
  return None
