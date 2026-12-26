AIDS-related deaths fell from 2.1 million in 2004 to 630,000 in 2024. (In November 2026 UNAIDS revised 2024 to [600,000 and put 2025 at 570,000](https://www.unaids.org/sites/default/files/2026-11/20261124_Global_HIV_Factsheet.pdf); the World Bank file used here does not have that yet.) The number of people living with HIV went the other way, from 30 million to 41 million. These are UNAIDS's yearly estimates for about 150 countries since 1990, as published by the World Bank.

## What stands out

- **More people are living with HIV every year**, because treatment keeps people alive and more than a million are newly infected each year. In 2000, 2% of people living with HIV were on treatment. By 2025 it was 78%.
- **South Africa has the most people living with HIV: 7.8 million in 2024**, about one in five of the world total. India is next with 2.6 million.
- **Eswatini has the highest adult rate.** In 2025, 22% of its people aged 15 to 49 were living with HIV, down from 31% in 2015.
- **New infections were higher in 2025 than in 2010 in at least 27 countries**, counting only those now above 500 a year. For about half of them the ranges overlap, so the rise is not certain. In Pakistan infections went from 14,000 to 44,000 and in the Philippines from 4,600 to 34,000, while the world total fell from 2.1 million to 1.2 million.

## Data

Nearly every country and world figure comes with UNAIDS's low and high bounds.

- `people-living-with-hiv-and-deaths.csv`: people living with HIV and AIDS-related deaths, by country, 1990 to 2024.
- `people-living-with-hiv-and-deaths-world.csv`: the same for the world.
- `new-infections-and-rates.csv`: new infections (also per 1,000 uninfected people), the adult rate (ages 15 to 49) and treatment coverage, by country, 1990 to 2025.
- `new-infections-and-rates-world-regions.csv`: the same for the world, and rates for some regions.
- `sources.csv`: the World Bank series behind each column, and its update date.

## Caveats

- **China, Russia and the United States have no figures**, nor do Ukraine, Iran, Turkey or Japan. Country rows add up to 35 million people living with HIV in 2024, against a world total of 41 million.
- **Other gaps:** India has counts for the latest year only. France has no deaths. Côte d'Ivoire, Senegal, Guatemala and 13 others have no new-infection figures. Canada stops at 2022.
- **These are modelled estimates, and some ranges are wide.** Deaths in 2024 could be anywhere from 490,000 to 820,000. DR Congo, Romania and Timor-Leste have no bounds.
- **Many small numbers mean "fewer than".** The source marks them, as in `<200` or `<0.1`; the `fewer_than` columns say which.
- **The two pairs of files come from different UNAIDS releases** (World Bank updates of 1 July 2026 for people living with HIV and deaths, 16 December 2026 for the rest). Don't divide one by the other.

## Source and licence

UNAIDS estimates, as published by the World Bank under [CC BY 4.0](https://datacatalog.worldbank.org/public-licenses#cc-by) through its [API](https://api.worldbank.org/v2/country/all/indicator/SH.HIV.TOTL?format=json&source=16&footnote=y). Regional rates are rounded. If you reuse the data, the World Bank's [dataset terms](https://www.worldbank.org/ext/en/legal/terms-conditions/datasets) ask for this credit:

- The World Bank: World Development Indicators: UNAIDS estimates
- The World Bank: Health Nutrition and Population Statistics: UNAIDS estimates

## Upkeep

Updated monthly: a job checks the World Bank's API, and new estimates arrive once or twice a year. Figures quoted here are from December 2026.
