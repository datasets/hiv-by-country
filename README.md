AIDS-related deaths fell from 2.1 million in 2004 to 630,000 in 2024. The number of people living with HIV went the other way, from 30 million to 41 million. This dataset has UNAIDS's yearly estimates for about 150 countries since 1990, as published by the World Bank.

## What stands out

- **More people are living with HIV every year, because treatment keeps them alive.** In 2000, 2% of people living with HIV were on treatment. By 2025 it was 78%.
- **South Africa has the most people living with HIV: 7.8 million in 2024**, about one in five of the world total. India is next with 2.6 million.
- **Eswatini has the highest adult rate.** In 2025, 22% of its people aged 15 to 49 were living with HIV, down from 31% in 2015.
- **New infections are still rising in at least 27 countries.** Worldwide they fell from 2.1 million in 2010 to 1.2 million in 2025. Over the same years they went from 14,000 to 44,000 in Pakistan and from 4,600 to 34,000 in the Philippines.

## Data

- `people-living-with-hiv-and-deaths.csv`: people living with HIV and AIDS-related deaths, by country, 1990 to 2024.
- `people-living-with-hiv-and-deaths-world.csv`: the same for the world.
- `new-infections-and-rates.csv`: new infections, new infections per 1,000 uninfected people, the rate among adults aged 15 to 49, and the share of people living with HIV on treatment, by country, 1990 to 2025.
- `new-infections-and-rates-world-regions.csv`: the same for the world, with rates for some World Bank regions.
- `sources.csv`: the World Bank series behind each column and when it was last updated.

## Caveats

- **China, Russia and the United States have no figures**, nor do Ukraine, Iran, Turkey or Japan. Country rows add up to 35 million people living with HIV in 2024, against a world total of 41 million.
- **India has counts for the latest year only**, so its trend can't be shown.
- **These are modelled estimates.** UNAIDS gives a low and a high bound for each one, but the World Bank's copy leaves them out.
- **The two pairs of files come from different UNAIDS releases.** The World Bank last updated deaths and people living with HIV on 1 July 2026, and new infections and rates on 16 December 2026. Each release revises earlier years, so don't divide a number in one by a number in the other.
- **Country counts of 100, 200 and 500 mean "fewer than".** No other number below 510 appears.

## Source and licence

UNAIDS estimates, as published by the World Bank under [CC BY 4.0](https://datacatalog.worldbank.org/public-licenses#cc-by), from the [World Bank API](https://api.worldbank.org/v2/country/all/indicator/SH.HIV.TOTL?format=json&source=16): World Development Indicators, and Health Nutrition and Population Statistics. Retrieved 23 December 2026. Credit UNAIDS and the World Bank. We put the series side by side and rounded regional rates to two decimals.

## Upkeep

Updated monthly: a job checks the World Bank's API each month, and new estimates arrive once or twice a year. It stops if the World Bank changes the licence. Figures quoted here are from December 2026.
