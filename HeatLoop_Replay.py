"""Reproduce the synthetic two-period HeatLoop example. Python 3; no dependencies.
All observations, tariffs, emissions factors and fixed costs are illustrative.
Run: python HeatLoop_Replay.py
"""
from statistics import mean

# Earlier evenings at the same hour: forecast coldness (degrees below 12 C),
# metered evening heat demand (MWh thermal). All six records are constructed.
HISTORY = [(0, .20), (1, .28), (1, .32), (2, .40), (6, .80), (8, 1.00)]
# Separate constructed test evenings: name, issued coldness forecast, actual demand.
TEST = [('Cold peak', 8, 1.0), ('Ordinary evening', 3, .5), ('False alarm', 8, .5)]
COP, TANK = 4., 1.
PRICE = (60., 180.)  # EUR / MWh electric, noon and evening
GRID = (200., 600.)  # kg CO2e / MWh electric
FIXED_COST = 1500.  # EUR/year incremental ML operations, assumed
x_bar, y_bar = (mean(col) for col in zip(*HISTORY))
slope = sum((x-x_bar)*(y-y_bar) for x,y in HISTORY)/sum((x-x_bar)**2 for x,_ in HISTORY)
intercept = y_bar-slope*x_bar

def dispatch(forecast, demand):
    # With a cheaper noon tariff, no losses and no overproduction planned,
    # the least-cost plan precharges the forecast volume up to tank capacity.
    charge = max(0., min(forecast, TANK))
    late = max(0., demand-charge)
    rejected = max(0., charge-demand)  # reset at horizon; no residual heat credit
    power = (charge/COP, late/COP)
    return dict(noon=charge, late=late, delivered=demand, rejected=rejected,
                electricity=sum(power), cost=sum(p*q for p,q in zip(PRICE,power)),
                carbon=sum(g*q for g,q in zip(GRID,power)))

if __name__ == '__main__':
    print(f'Synthetic same-hour mean={y_bar:.2f}; fitted demand={intercept:.2f}+{slope:.2f}*coldness')
    for name,x,actual in TEST:
        c,d = dispatch(y_bar,actual),dispatch(intercept+slope*x,actual)
        print(name)
        for policy,run in [('C: same-hour mean',c),('D: regression',d)]:
            print(' ',policy,', '.join(f'{k}={v:.3f}' for k,v in run.items()))
        print(f"  Savings: EUR {c['cost']-d['cost']:.2f}; kg CO2e {c['carbon']-d['carbon']:.2f}")
    peak = dispatch(y_bar,1)['cost']-dispatch(intercept+slope*8,1)['cost']
    miss = dispatch(intercept+slope*8,.5)['cost']-dispatch(y_bar,.5)['cost']
    print(f'Break-even cold peaks with 20 false alarms: {(FIXED_COST+20*miss)/peak:.0f}')

