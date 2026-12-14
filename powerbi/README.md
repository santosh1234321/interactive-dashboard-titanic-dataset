# Power BI dashboard

| File | Use |
|---|---|
| `Titanic.pbix` | The dashboard in one file, with data loaded. Double-click to open it |
| `Titanic.pbip` and the two folders | The same dashboard as a text project that Git can track |

## Refresh or edit

`Titanic.pbix` opens with its data already inside. To refresh from the CSV:

1. **Home > Transform data (arrow) > Edit parameters**.
2. Set `DataFolder` to the full path of `data\processed`. It is currently `C:\Projects\titanic\data\processed`.
3. Click **Refresh**, then **Apply changes** if Power BI asks.

The `.pbip` project holds no data, so refresh it after opening. Keep the repository in a short path, because project files are deeply nested.

`Titanic.pbix` and the project are separate copies. After editing one, use **File > Save as** to update the other.

## Getting around

The sidebar holds page navigation and the four filters. In Power BI Desktop, **Ctrl+click** a navigation button or the Back arrow.

## Small groups

The drill-down, age, fare and port rate charts use `Survival Rate (15+)`, which hides groups under 15 passengers. For example, 100% of 4 senior women survived, which is too few to compare.

## Check the numbers

With no filters the Overview page should show:

| Card | Value |
|---|---|
| Passengers | 891 |
| Survivors | 342 |
| Survival rate | 38.4% |
| Female survival rate | 74.2% |
| Male survival rate | 18.9% |
| Median fare per person | 8.85 |

## Pages and interactions

| Page | Answers | Try |
|---|---|---|
| Overview | Who was aboard, who survived | Slicers (synced across the three main pages), click a bar to cross-filter |
| Who Survived | How sex, class and age combine | Drill down class to age group; expand the matrix |
| Family, Fare & Port | What adds context | Drill from family type to family size |
| Passenger Details (hidden) | Who is behind a number | Right-click a bar > **Drill through** |

The text boxes describe all 891 passengers and do not change with filters.
