# Titanic survival: insights report

## The question

Which passenger groups were more likely to survive, and how far can each explanation be trusted?

## Headline numbers

| Measure | Value |
|---|---|
| Passengers in the data | 891 |
| Survivors | 342 (38.4%) |
| Female / male survival rate | 74.2% / 18.9% |
| 1st / 2nd / 3rd class survival rate | 63.0% / 47.3% / 24.2% |
| Average recorded age | 29.7 (177 ages missing) |

## Findings

### 1. Sex and class have to be read together

| Class | Women | Men |
|---|---|---|
| 1st | 96.8% (91 of 94) | 36.9% (45 of 122) |
| 2nd | 92.1% (70 of 76) | 15.7% (17 of 108) |
| 3rd | 50.0% (72 of 144) | 13.5% (47 of 347) |

Women did better in every class, but a woman in 3rd class was about half as likely to survive as one in 1st. For men, the step is between 1st class and the rest.

![Class and sex](../images/01_class_and_sex.png)

### 2. Children were the exception to the gap between sexes

Among children under 12, girls survived at 59% and boys at 56%. From age 12 upwards the female rate is far higher than the male rate. This fits the "women and children first" account, though the data cannot show what happened during the evacuation.

![Age and sex](../images/02_age_and_sex.png)

### 3. Family size is not a straight line

Solo travellers survived at 30%, families of 2 to 4 at 58% and families of 5 or more at 16%. Of the 62 passengers in large families, 54 were in 3rd class, so class explains part of the last figure.

![Family size](../images/03_family_size.png)

### 4. Fare mostly repeats what class already says

Higher fare per person goes with higher survival overall. Within 1st class (about 65% in both large fare bands) and within 3rd class (21% to 27%) there is little difference.

![Fare within class](../images/04_fare_within_class.png)

### 5. Port of embarkation is partly a mix effect

Cherbourg passengers survived at 55%, against 34% for Southampton. Half of Cherbourg's passengers were in 1st class, against a fifth of Southampton's. A gap remains within class, most clearly in 3rd (38% against 19%), but the mix of men and women also differs by port. The port should not be read as a cause.

![Port within class](../images/05_port_within_class.png)

### 6. Missing data is informative

Passengers with no recorded age survived at 29%, against 41% for those with one. Deleting those rows would raise the apparent survival rate, so they are kept and labelled *Unknown*.

## Takeaways, in business terms

1. **Segment before concluding.** The overall 38% hides a range from 14% to 97%.
2. **Check what else differs between two groups.** Fare and port look important until class is held fixed.
3. **Audit missing values before filling them.** A median fill had turned the most common survivor age from 24 into 28.
4. **Show the group size next to every rate.** Some striking rates rest on a handful of people.
5. **For safety planning:** outcomes differed sharply by ticket class. An organisation reviewing an incident like this would want to test whether access to exits depended on where people were placed. This data raises the question but cannot answer it.

## Limitations

- **Sample:** 891 passengers, out of roughly 2,200 people aboard. Crew are not included, and how the sample was chosen is not documented here.
- **No causal claims:** these are associations. Location on the ship, language and crew decisions are not in the data.
- **Missing values:** 20% of ages and 77% of cabin numbers are missing, so cabin and deck were not analysed.
- **Fare per person** divides by ticket holders found in this file only, so it can overstate the true share. 15 passengers have no fare recorded.
- **Family size** counts siblings, spouses, parents and children, not friends or servants.
- **No statistical testing or prediction model:** differences between small groups may be chance.
