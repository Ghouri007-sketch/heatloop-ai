"""Danish DMA A forecast check. Run alongside dma_a_jan2016_extract.csv.
Source: Ramachandran, Bayer, Maier and Chatterjee, Zenodo record 17398331,
dma_a_aggregated.csv, CC BY 4.0. Extract: Jan 2016, 11:00 and 18:00 UTC.
Forecast issued after the morning interval closes; assumes immediate meter availability.
"""
from pathlib import Path
import csv
from statistics import mean
with Path(__file__).with_name('dma_a_jan2016_extract.csv').open() as f:
    rows = list(csv.DictReader(f))
assert len(rows) == 31 and len({r['date'] for r in rows}) == 31
x = [float(r['heat_11utc_kwh']) for r in rows]
y = [float(r['heat_18utc_kwh']) for r in rows]
mx, my = mean(x[:21]), mean(y[:21])
slope = sum((v-mx)*(z-my) for v,z in zip(x[:21],y[:21]))/sum((v-mx)**2 for v in x[:21])
for name, preds in [('Evening training mean',[my]*10),('Previous evening',y[20:30]),
                    ('Latest morning reading',x[21:]),('Fitted regression',[my+slope*(v-mx) for v in x[21:]])]:
    print(name, round(mean(abs(p-z) for p,z in zip(preds,y[21:])),2),'kWh MAE')

