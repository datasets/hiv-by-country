# Provenance

World Bank API responses, retrieved 23 December 2026 with User-Agent `DataHub (+https://datahub.io)`. The data files are gzipped here; the hash is of the file as stored. api.worldbank.org has no robots.txt (404). Nothing was taken from UNAIDS's or WHO's sites.

Licence: each series' metadata says `License_Type`: "CC BY-4.0". The four World Development Indicators series also give `License_URL`: https://datacatalog.worldbank.org/public-licenses#cc-by; the two Health Nutrition and Population Statistics series give no URL. None of the six carries a note restricting third-party data. The metadata is kept here as evidence, and `scripts/build.py` stops if a licence changes.

Database dates: World Development Indicators (2) last updated 2026-12-16; Health Nutrition and Population Statistics (16) last updated 2026-07-01.

Why the two databases are kept apart: Health Nutrition and Population Statistics also has a new infections series (not used here), and 3,057 of its 5,089 values differ from the World Development Indicators copy, so the two come from different UNAIDS releases. The World Development Indicators source note still says "date published: 2025-07", but the figures run to 2025, so they must come from a later release; the World Bank does not name it.

The definition of SH.HIV.TOTL says "ages 0-49" while its name says adults 15+ and children. The numbers are all ages: the World Bank's separate series for adults 15+ (39.4 million) and children (1.4 million) add up to its 40.8 million for 2024.

| File | URL | sha256 |
|---|---|---|
| SH.HIV.INCD.TL.json.gz | https://api.worldbank.org/v2/country/all/indicator/SH.HIV.INCD.TL?format=json&per_page=30000&source=2 | f16e7ca067ec5a6bb3242514796d104fa1157e6b1623089ee27aa2079789c65c |
| SH.HIV.INCD.TL.metadata.json | https://api.worldbank.org/v2/sources/2/series/SH.HIV.INCD.TL/metadata?format=json | 87b4b4d8c5c0ddadc3033d949cb861d759e8a409eb0df21d362caad303e13b88 |
| SH.HIV.INCD.TL.P3.json.gz | https://api.worldbank.org/v2/country/all/indicator/SH.HIV.INCD.TL.P3?format=json&per_page=30000&source=2 | bfdadf755a3bb2ccb067bdb487020ddd8136810c313273c93c5b3590d5e0dcf8 |
| SH.HIV.INCD.TL.P3.metadata.json | https://api.worldbank.org/v2/sources/2/series/SH.HIV.INCD.TL.P3/metadata?format=json | 60f17535a386a0eda7bfe462a5fd290e14ea90266b5e0e524b2c9f45a3ce6229 |
| SH.DYN.AIDS.ZS.json.gz | https://api.worldbank.org/v2/country/all/indicator/SH.DYN.AIDS.ZS?format=json&per_page=30000&source=2 | 40772c2f3dccb38b6df918d3083388f60e04b15d55aa6b18b6f9615b381dfec0 |
| SH.DYN.AIDS.ZS.metadata.json | https://api.worldbank.org/v2/sources/2/series/SH.DYN.AIDS.ZS/metadata?format=json | ffd9351db53672e5357f95d3e330c99b92a9922a5e9c75a49fd6260b8cfe38f5 |
| SH.HIV.ARTC.ZS.json.gz | https://api.worldbank.org/v2/country/all/indicator/SH.HIV.ARTC.ZS?format=json&per_page=30000&source=2 | 69397e127fdd2caaeb687d11bad728e8965b30095868a0d2699d2ecbe8f6ea58 |
| SH.HIV.ARTC.ZS.metadata.json | https://api.worldbank.org/v2/sources/2/series/SH.HIV.ARTC.ZS/metadata?format=json | 5c481efcb42d8e262affdb536610af9caf66b8c93c7a8bc7281471d3e45fa9dc |
| SH.HIV.TOTL.json.gz | https://api.worldbank.org/v2/country/all/indicator/SH.HIV.TOTL?format=json&per_page=30000&source=16 | 53aa66ffc37169791c6cd6f450ce5cd656630e207f5def47bc203440a78fc42e |
| SH.HIV.TOTL.metadata.json | https://api.worldbank.org/v2/sources/16/series/SH.HIV.TOTL/metadata?format=json | 8ec7046c4821f493b7bf649c139ed9ee0f87ed5735ac56f31b17f1ddca56eef9 |
| SH.DYN.AIDS.DH.json.gz | https://api.worldbank.org/v2/country/all/indicator/SH.DYN.AIDS.DH?format=json&per_page=30000&source=16 | dfb48440634160512713c3aa6adb9b9c98812bfbaee4c8872a5d497386a29fb6 |
| SH.DYN.AIDS.DH.metadata.json | https://api.worldbank.org/v2/sources/16/series/SH.DYN.AIDS.DH/metadata?format=json | bc8ee9c8d319c14f1dc13bfee4a299172b30d287bc59d9acc9d7cf7471d54293 |
