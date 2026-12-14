# Titanic Survival Analysis and BI Dashboard

Which passenger groups were more likely to survive the Titanic, and how far can each explanation be trusted? This project takes the raw passenger file through cleaning, feature engineering, SQL and Python analysis into a Power BI dashboard.

**Tools:** Python (pandas, NumPy, Matplotlib, Seaborn), SQL (SQLite), Power BI (Power Query, DAX)

## Why this project

The Titanic sank in April 1912 and about 1,500 of the roughly 2,200 people aboard died. The disaster led to the first International Convention for the Safety of Life at Sea (SOLAS) in 1914, which addressed lifeboat places and radio watches.

Survival was not evenly spread. This project uses descriptive statistical analysis to measure who survived, how sex, class, age and family size combine, and which patterns still hold when like is compared with like.

The history is the case study. The same skills apply to everyday analyst work:

| On this data | In a business setting |
|---|---|
| Survival rate split by class and sex | KPIs broken down by customer segment |
| Fare effect shrinking once class is held fixed | Checking confounders before recommending action |
| Missing ages flagged instead of blindly filled | Data quality checks before reporting |
| Rates hidden for very small groups | Not acting on thin evidence |
| Dashboard with filters and drill-down | Letting stakeholders explore for themselves |

## Key findings

- **38%** of 891 passengers survived: **74%** of women and **19%** of men.
- Sex and class together range from **97%** (women, 1st class) to **14%** (men, 3rd class).
- For children under 12 the gap between sexes nearly vanishes (girls 59%, boys 56%).
- Small families (58%) did better than solo travellers (30%) and large families (16%).
- Within a class, paying a higher fare made little difference.

![Survival by class and sex](images/01_class_and_sex.png)

Full analysis and limitations: [insights report](reports/insights_report.md).

## Dashboard

Four Power BI pages: Overview, Who Survived, Family, Fare & Port, and a drill-through page listing passengers. It has a dark theme, sidebar page navigation, synced slicers, drill-down, cross-filtering and DAX measures.

Open [`powerbi/Titanic.pbix`](powerbi/Titanic.pbix) in Power BI Desktop, or see [the dashboard notes](powerbi/README.md).

![Overview page](images/dashboard/1_overview.jpg)
![Who Survived page](images/dashboard/2_who_survived.jpg)
![Family, Fare and Port page](images/dashboard/3_family_fare_port.jpg)

## Run it

From the repository root:

```bash
pip install -r requirements.txt
python src/prepare_data.py     # build data/processed/passengers.csv
python src/run_sql.py          # answer the questions in SQL
python src/charts.py           # refresh images/
python tests/test_project.py   # check that everything agrees
jupyter notebook notebooks/titanic_analysis.ipynb
```

## Structure

| Path | Contents |
|---|---|
| `data/` | Raw file and processed output |
| `src/` | Cleaning pipeline, charts, SQL runner |
| `sql/` | Analysis queries |
| `notebooks/` | Step-by-step analysis |
| `powerbi/` | Dashboard project and theme |
| `reports/` | Insights report |
| `docs/` | Data dictionary |
| `tests/` | Consistency checks |
| `legacy/` | The first version (ipywidgets script and web page) |

## Changes from the first version

- One cleaning pipeline reads the CSV in this repository.
- Missing ages are flagged instead of filled with the median, which had distorted the most common survivor age.
- A Power BI dashboard replaces the web page, which depended on a backend that was not included.

## Data

The standard 891-row Titanic passenger file widely used for teaching.
