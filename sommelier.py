"""Sommelier toolkit: pricing, wine-list formatting, serving guide."""
def bottle_price(cost, markup=2.5, high_cost=3000, high_markup=2.0):
    m = high_markup if cost > high_cost else markup
    return round(cost * m)
def glass_price(bottle, glasses=5):
    return round(bottle / glasses)
def format_wine(producer, grape="", sub_region="", region="", country="", vintage=""):
    parts=[producer,grape,sub_region,region,country,str(vintage) if vintage else ""]
    return ", ".join(p for p in parts if p)
SERVING={"sparkling":("6-8C","no decant"),"white":("8-12C","young white 15 min"),"red":("16-18C","young red 30-60 min"),"sweet":("6-10C","no decant")}
def serving(kind):
    return SERVING.get(kind.lower(),("16-18C","depends"))
if __name__=="__main__":
    print(format_wine("Penfolds Bin 389","Cabernet Shiraz","","South Australia","Australia",2022))
    print(bottle_price(400),glass_price(bottle_price(400)))
    print(serving("red"))
