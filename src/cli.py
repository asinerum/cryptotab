"""
Usage:
  cryptotab (-h|--help)
  cryptotab [-s <starting_date>] [-e <ending_date>] [-l <symbols_list>] [-c <stable_coin>] [-f <symbols_file>]

Arguments:
  -s, --start      Starting date of chart
  -e, --end        Ending date of chart
  -l, --list       Crypto symbols list for chart
  -c, --coin       Stable coin for crypto evaluation
  -f, --file       YAML file containing symbols list
  <starting_date>  A date string in UK format d/m/yyyy
  <ending_date>    A date string in UK format d/m/yyyy
  <symbols_list>   A list of charting coins, eg. "BTC,ETH", or "?" for manual input
  <stable_coin>    A big Binance stable coin, eg. "USDT" or "USDC"
  <symbols_file>   Standard YAML file with a list of symbols
"""

from cometaz.cli import main as bin_main, input_data, show_chart

from .bin import *

def build_chart_images(
  symbols: list,
  start: date,
  end: date,
  metrics: list=METRICS) -> list:
  plotter = html_metrics_plot(
    label=LABEL_COMPARISON,
    metrics=metrics,
    plot_func=binance_fluctuation_plot(
      symbols=symbols,
      start=start,
      end=end,
      client=client),
    response_func=None)
  clear_binance_data()
  return plotter

def run(args):
  try:
    bisymbols, start, end = input_data(args)
    print("Adjusted ISO starting:", start)
    print("Adjusted ISO ending:", end)
    show_chart(build_chart_images(bisymbols, start, end))
  except Exception as e:
    print(f"Error: {e}")

def main():
  bin_main(run, APP_DESC)

if __name__ == "__main__":
  main()
