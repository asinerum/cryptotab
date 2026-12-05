from tagrepo.environ import set_environ
from cometaz.cli import read_yaml

from cryptobin import *

SYMB = "symb"
NAME = "name"

DEF_COINS = {"Defaults": [
  {SYMB: "BTC", NAME: "Bitcoin"},
  {SYMB: "ETH", NAME: "Ethereum"},
  {SYMB: "BNB", NAME: "BNB"},
  {SYMB: "SOL", NAME: "Solana"},
  ]
}

if SYMBOLS_LIST: DEF_COINS = {"Favorites": [{SYMB: x.strip().upper(), NAME: x.strip()} for x in SYMBOLS_LIST.split(",")]}

coin_data_adjust = lambda data: {k: [{SYMB: x, NAME: y} for x, y in v.items()] for k, v in data.items()}
add_suffix = lambda var, *args: str(var) + "".join(list(map(str, args)))

def coin_data_load(file: str) -> dict:
  coins = read_yaml(file)
  if coins and type(coins[next(iter(coins))]) is dict:
    coins = coin_data_adjust(coins)
  if not coins:
    coins = DEF_COINS.copy()
  return coins

COINS = coin_data_load("list.yaml")

def html_coin_checkbox(symbol: dict, list_name: str="symbols", stuff: str=STABLE_COIN, symb=SYMB, name=NAME, symb_func=add_suffix) -> str:
  return html_checkbox(symb_func(symbol[symb], stuff), list_name, labelfunc=lambda arg: symbol[name])

def html_coin_group_checkboxes(group: list[dict], list_name: str="symbols", stuff: str=STABLE_COIN, symb=SYMB, name=NAME, symb_func=add_suffix) -> str:
  content_html = ""
  for symbol in group:
    content_html += html_coin_checkbox(symbol, list_name=list_name, stuff=stuff, symb=symb, name=name, symb_func=symb_func)
  return content_html

def html_coin_checkboxes(coins: dict=COINS, list_name: str="symbols", stuff: str=STABLE_COIN, symb=SYMB, name=NAME, symb_func=add_suffix) -> str:
  content_html = ""
  for key, group in coins.items():
    content_html += html_fieldset(key.title(), html_coin_group_checkboxes(group, list_name=list_name, stuff=stuff, symb=symb, name=name, symb_func=symb_func))
  return content_html

set_environ("PRICE_FLUCTUATION", "Price Fluctuation")
set_environ("VOLUME_FLUCTUATION", "Volume Fluctuation")
set_environ("MARTKETCAP_FLUCTUATION", "Martketcap Fluctuation")
set_environ("SURPLUS_FLUCTUATION", "Profit Fluctuation")

set_environ("FORM_TITLE", "Crypto Comparison")
