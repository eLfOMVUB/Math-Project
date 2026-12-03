# Math-Project: Consumer spending across EU countries 

## Question:
Do spending patterns for young and old households in Belgium differ from other countries (other EU countries)?

## Data source:
Structure of consumption expenditure by age of the reference person and COICOP consumption purpose (Eurostat).
This dataset contains spending patterns across different countries, ages and different types of goods.
Link to the dataset website: https://ec.europa.eu/eurostat/databrowser/view/hbs_str_t225__custom_24566645/default/table

## Analyses:
1. Young and old households in Belgium: for each spending category, comparing the share of under-30s and 60+ households in 2020 and compute the gap (60+ minus under 30).
2. Belgium and other EU countries: computing the same gap for every EU country, the EU mean, the standard deviation, and Belgium's z-score: z = (Belgium gap − EU mean) / EU std.

## Main findings:
In Belgium, older households spend a bigger share on health and food; young households spend more on transport, clothing and restaurants. This is the same direction as in the rest of the EU.
The big difference is housing: in most EU countries older households spend much more on housing than young ones (EU average gap +65 per mille), but in Belgium the gap is only +2 (z = −1.69). Young Belgians already spend about 35% of their budget on housing.

## Repository structure:
- analysis.py: all code
- data/: the Eurostat dataset (CSV)
- figures/: the figures as PDF (PNG for the website)
- index.html: the website

## Website:
https://elfomvub.github.io/Math-Project/

## Use of modern AI tools:
As allowed in the project guidelines, I used modern AI tools (Claude) to assist with writing the code and developping the website, as well as searching for the dataset, interpreting the results, and generating visualisations.
