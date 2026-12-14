# Data dictionary: `data/processed/passengers.csv`

One row per passenger. Built by `src/prepare_data.py`.

| Field | Meaning |
|---|---|
| PassengerId, Name, Ticket, SibSp, Parch, Fare | As in the raw file |
| Survived, SurvivalStatus | 1 / 0 and its label |
| Pclass, PassengerClass | Ticket class as number and label |
| Sex | Female or Male |
| Port | Cherbourg, Queenstown, Southampton or Unknown |
| Title | Mr, Mrs, Miss, Master or Other, taken from the name |
| Age | Recorded age; blank if missing |
| AgeStatus | Recorded or Missing |
| AgeEstimated | Recorded age, or the median for the same title and class. Not used in any KPI or chart |
| AgeGroup | Child 0-11, Teen 12-17, Young adult 18-34, Adult 35-59, Senior 60+, Unknown |
| FamilySize | SibSp + Parch + 1 |
| FamilyType | Solo, Small (2-4), Large (5+) |
| TicketSize | Passengers in this file sharing the ticket |
| FarePerPerson | Fare / TicketSize |
| FareBand | Band of FarePerPerson (1912 pounds); "No fare recorded" for zero |
| Deck, CabinRecorded | First letter of the cabin, and whether a cabin is recorded |
| AgeGroupSort, FamilyTypeSort, FareBandSort | Display order for the labels |
