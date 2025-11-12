num={1,2,3}
let={"a","b","c"}
com=list(zip(num,let))
print(com)
tens=[11,22,33,44,55]
huns=[111,222,333,444,555]
for x,y in zip(tens,huns[::-1]):
    print(x,y)
stocks=["aapl","nvda","amzn"]
prices=[238.34,287.67,164.59]
ovrdic={stocks: prices for stocks, prices in zip (stocks,prices)}
print(ovrdic)