# HeatLoop AI

Should a data centre charge a thermal storage tank at noon for an evening heat buyer? HeatLoop compares a fixed schedule, a recent meter reading and a learned forecast. Our proposal starts with lighter automation and tests recommendations in shadow mode while the operator retains control.

[Seven-minute Dragon’s Den pitch](HeatLoop_Dragons_Den.pptx) · [Three-speaker script](HeatLoop_Seven_Minute_Script.docx)

## Reproduce the analysis

Run both commands from the repository root with Python 3.8 or later. Both scripts use the standard library and local data.

~~~sh
python Field_Forecast_Check.py
python HeatLoop_Replay.py
~~~

### District heating measurements

The forecast check uses Danish area A, with 1–21 January 2016 for fitting and 22–31 January for testing. It predicts 18:00 UTC consumption assuming the 11:00 interval is available by noon. Mean absolute error on ten held-out evenings was lowest for the latest meter reading.

| Forecast | Mean absolute error (kWh) |
| --- | ---: |
| Latest morning reading | 201.93 |
| Linear regression on morning demand | 246.63 |
| Previous evening | 260.29 |
| Training-period evening mean | 710.98 |

The short winter sample supports testing a simple baseline across additional seasons before deploying a learned forecast.

### Simulated heat-pump scheduling

A separate two-period simulation fits a temperature-based forecast on six constructed observations and compares it with a same-hour mean. The heat pump has a coefficient of performance of four, the lossless tank holds 1 MWh of heat and any surplus at the end is rejected. Prices and grid emissions are illustrative.

| Scenario | Electricity cost saved | Emissions avoided |
| --- | ---: | ---: |
| Cold peak | €15 | 50 kg CO₂e |
| Ordinary evening | €0 | 0 kg CO₂e |
| False alarm | −€7.50 | −25 kg CO₂e |

The simulation demonstrates how forecast errors can affect dispatch. Site savings remain unverified. A pilot would record delivered heat, displaced heating, electricity, water and safety events. The operator can override recommendations and restore the local schedule.

## Sources and attribution

- Adithya Ramachandran, Siming Bayer, Andreas Maier and Satyaki Chatterjee, [A Real World Multi Year Hourly District Heating Demand Data for Denmark](https://zenodo.org/records/17398331), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The included CSV selects January 2016 from dma_a_aggregated.csv and reshapes 11:00 and 18:00 UTC readings into two daily columns.
- [Bytes2Heat, FRANKY case, page 35](https://www.bytes2heat.de/static/files/20240403_BP%C3%9C_V2404_eng.pdf#page=35), for the Frankfurt temperature example.
