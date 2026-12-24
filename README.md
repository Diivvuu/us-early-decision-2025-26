# Early Decision admissions at 54 US colleges

Early Decision and overall first-year admission counts for 54 US colleges, read from each college's own Common Data Set. Most rows are the 2025-26 edition. The `cds_edition` column gives the edition for every row.

## Columns

| Column | Meaning |
|---|---|
| unitid | US Department of Education college id |
| college | College name |
| cds_edition | Common Data Set edition |
| ed_applicants, ed_admitted | Early Decision applications and admissions (question C21) |
| ed_admit_rate_pct | ed_admitted / ed_applicants |
| all_applicants, all_admitted | All first-year applicants and admissions (question C1) |
| overall_admit_rate_pct | all_admitted / all_applicants. Includes Early Decision |
| non_ed_admit_rate_pct | Rate after taking Early Decision out of both counts |
| ed_share_of_admits_pct | ed_admitted / all_admitted |
| source_url | The document the counts were read from, or the college's page that lists it |

## Limits

- This is not a random sample. It covers colleges that offer Early Decision and publish the counts.
- Colleges count deferred Early Decision applicants in different ways, so treat `non_ed_admit_rate_pct` as an estimate.
- A higher Early Decision rate does not show that applying early raises one student's chances. Early pools often include recruited athletes and other applicants a college already wants.
- `ed_share_of_admits_pct` is a share of admitted students, not of the enrolled class.
- The blank 2025-26 form prints "Fall 2024 entering class" above question C21 and some colleges left it unchanged. Their answers are treated as 2025-26.

## Files

`us_early_decision.csv` is the source. `build.py` makes `data.json` and `index.html` from it. The page is at https://diivvuu.github.io/us-early-decision-2025-26/

## Credit

Compiled by Medhya Labs for Knwdle. A browsable version is at https://knwdle.com/us-colleges/data/early-decision-acceptance-rates

Licence: CC BY 4.0.
