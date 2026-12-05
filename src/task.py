from .environ import *
from .tab import *

def clear_binance_data():
  global binance_data
  binance_data = {}

def binance_fluctuation_plot(symbols: list, start: date, end: date, client: Client, valfield="pct_change_0", devprefix="dev_"):
  global binance_data
  if not binance_data: binance_data = binance_core_data(symbols=symbols, start=start, end=end, client=client)
  def plot(metric: str):
    if metric in [VOLUME_FLUCTUATION]:
      key = "volumes"
    elif metric in [MARTKETCAP_FLUCTUATION]:
      key = "caps"
    else:
      key = "rates"
    for symbol, data in binance_data.items():
      frame = Frame([data[key]])
      if metric in [SURPLUS_FLUCTUATION]:
        data["chart"] = frame.diffdev(0)[devprefix + valfield].tolist()
      else:
        data["chart"] = frame.getdiff(0)[valfield].tolist()
      plt.plot(data["dates"], data["chart"], label=symbol)
  return plot
