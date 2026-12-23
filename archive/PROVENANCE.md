# Provenance

World Bank API responses, retrieved 23 December 2026 with User-Agent `DataHub (+https://datahub.io)`. The data files are gzipped here; the hash is of the file as stored. api.worldbank.org has no robots.txt (404). Nothing was taken from UNAIDS's or WHO's sites.

Licence: each series' metadata says `License_Type`: "CC BY-4.0". The four World Development Indicators series also give `License_URL`: https://datacatalog.worldbank.org/public-licenses#cc-by; the two Health Nutrition and Population Statistics series give no URL. None of the six carries a note restricting third-party data. The metadata is kept here as evidence, and `scripts/build.py` stops if a licence changes.

Dataset terms: https://www.worldbank.org/ext/en/legal/terms-conditions/datasets (read 23 December 2026) give CC BY 4.0 "unless specifically labeled otherwise", and ask for attribution "in the following format: The World Bank: Dataset name: Data source (if known)". The same requirement passes to anyone who reuses the data. Limits on third-party data, where they exist, are stated in the series metadata; there are none here.

Footnotes: the API gives UNAIDS's bounds and its < and > marks as a footnote on each value when `&footnote=y` is added. `scripts/build.py` reads them with one strict pattern and stops at any note that does not fit. All fitted on 23 December 2026. No values for the Democratic Republic of the Congo, Romania or Timor-Leste have a footnote.

Database dates: World Development Indicators (2) last updated 2026-12-16; Health Nutrition and Population Statistics (16) last updated 2026-07-01.

Why the two databases are kept apart: Health Nutrition and Population Statistics also has a new infections series (not used here), and 2,500 of the 4,532 values the two copies share differ (another 557 of its values have no counterpart), so the two come from different UNAIDS releases. The World Development Indicators source note still says "date published: 2025-07", but the figures run to 2025, so they must come from a later release; the World Bank does not name it.

The definition of SH.HIV.TOTL says "ages 0-49" while its name says adults 15+ and children. The numbers are all ages: the World Bank's separate series for adults 15+ (39.4 million) and children (1.4 million) add up to its 40.8 million for 2024.

| File | URL | sha256 |
|---|---|---|
| SH.HIV.INCD.TL.json.gz | https://api.worldbank.org/v2/country/all/indicator/SH.HIV.INCD.TL?format=json&per_page=30000&source=2&footnote=y | 044dcada675cf2ffa7cdf58264696c56e57a624658575b1c9213b2d96427f200 |
| SH.HIV.INCD.TL.metadata.json | https://api.worldbank.org/v2/sources/2/series/SH.HIV.INCD.TL/metadata?format=json | 87b4b4d8c5c0ddadc3033d949cb861d759e8a409eb0df21d362caad303e13b88 |
| SH.HIV.INCD.TL.P3.json.gz | https://api.worldbank.org/v2/country/all/indicator/SH.HIV.INCD.TL.P3?format=json&per_page=30000&source=2&footnote=y | aef5f627c423a3116ae12fef8cb26370f7404f0e1327f9e5cfa706f7ae3bfc18 |
| SH.HIV.INCD.TL.P3.metadata.json | https://api.worldbank.org/v2/sources/2/series/SH.HIV.INCD.TL.P3/metadata?format=json | 60f17535a386a0eda7bfe462a5fd290e14ea90266b5e0e524b2c9f45a3ce6229 |
| SH.DYN.AIDS.ZS.json.gz | https://api.worldbank.org/v2/country/all/indicator/SH.DYN.AIDS.ZS?format=json&per_page=30000&source=2&footnote=y | 47b3ee38a66d72e4a291f203064fe039c51f7eab19bda9744e192ffa8bec0f4a |
| SH.DYN.AIDS.ZS.metadata.json | https://api.worldbank.org/v2/sources/2/series/SH.DYN.AIDS.ZS/metadata?format=json | ffd9351db53672e5357f95d3e330c99b92a9922a5e9c75a49fd6260b8cfe38f5 |
| SH.HIV.ARTC.ZS.json.gz | https://api.worldbank.org/v2/country/all/indicator/SH.HIV.ARTC.ZS?format=json&per_page=30000&source=2&footnote=y | 319d98ae1af5703ff0e4a2e150a3569cee7b69bb62d8186ed1be77e064afea8d |
| SH.HIV.ARTC.ZS.metadata.json | https://api.worldbank.org/v2/sources/2/series/SH.HIV.ARTC.ZS/metadata?format=json | 5c481efcb42d8e262affdb536610af9caf66b8c93c7a8bc7281471d3e45fa9dc |
| SH.HIV.TOTL.json.gz | https://api.worldbank.org/v2/country/all/indicator/SH.HIV.TOTL?format=json&per_page=30000&source=16&footnote=y | e6c3c22a25f373d0847320e1be710bfb743f9e4a97495cfec18470e11b0ac621 |
| SH.HIV.TOTL.metadata.json | https://api.worldbank.org/v2/sources/16/series/SH.HIV.TOTL/metadata?format=json | 8ec7046c4821f493b7bf649c139ed9ee0f87ed5735ac56f31b17f1ddca56eef9 |
| SH.DYN.AIDS.DH.json.gz | https://api.worldbank.org/v2/country/all/indicator/SH.DYN.AIDS.DH?format=json&per_page=30000&source=16&footnote=y | 9ea9652d6259696316dbe710016fc958120001dd461740cfd6e1a9c8e9d55dbe |
| SH.DYN.AIDS.DH.metadata.json | https://api.worldbank.org/v2/sources/16/series/SH.DYN.AIDS.DH/metadata?format=json | bc8ee9c8d319c14f1dc13bfee4a299172b30d287bc59d9acc9d7cf7471d54293 |
