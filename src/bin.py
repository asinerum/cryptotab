from jinja2 import Template

from .task import *

APP_PORT = 8087
APP_DESC = "Crypto Comparison Toolkit"

METRICS = [
  PRICE_FLUCTUATION,
  VOLUME_FLUCTUATION,
  MARTKETCAP_FLUCTUATION,
  SURPLUS_FLUCTUATION,
]

def form_content():
  return f'''
    <form method="post">
    <p>{html_coin_checkboxes()}</p>
    <p>{html_form_date_range()}</p>
    <p>{html_submit_button()}</p>
    </form>
    '''

def form_page():
  return Template(APP_TMP_SIMPLE_PAGE).render(
    APP_CHARSET=APP_CHARSET,
    APP_VIEWPORT=APP_VIEWPORT,
    APP_TITLE=APP_DESC,
    FORM_TITLE=FORM_TITLE,
    FORM_BODY=form_content())

def homepage(formpage=form_page):
  async def submit(request: Request):
    if request.method == "GET":
      return HTMLResponse(formpage())
    else:
      form = await request.form()
      symbols = form.getlist("symbols")
      start, end = get_form_date_range(form)
      plotter = html_metrics_plot(
        label=LABEL_COMPARISON,
        metrics=METRICS,
        plot_func=binance_fluctuation_plot(symbols, start=start, end=end, client=client))
      clear_binance_data()
      return plotter
  return submit
