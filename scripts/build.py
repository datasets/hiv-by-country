"""Build the HIV and AIDS files from the World Bank's API (UNAIDS estimates, republished under CC BY 4.0).

Two World Bank databases hold these series and are updated at different times, so each has its own files:
  World Development Indicators (2):                 new infections, incidence, adult rate, treatment coverage
  Health Nutrition and Population Statistics (16):  people living with HIV, AIDS-related deaths
Nothing is taken from UNAIDS's or WHO's sites. Every run checks that the World Bank still marks each series
CC BY 4.0, and stops if it does not. Standard library only. Run: python3 scripts/build.py
"""
import csv
import json
import time
import urllib.error
import urllib.request
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
API = "https://api.worldbank.org/v2/"
# (database id, file stem, [(series, column, is a count)])
GROUPS = [
    (2, "new-infections-and-rates", [("SH.HIV.INCD.TL", "new_infections", True),
                                     ("SH.HIV.INCD.TL.P3", "new_infections_per_1000", False),
                                     ("SH.DYN.AIDS.ZS", "adult_rate_15_49", False),
                                     ("SH.HIV.ARTC.ZS", "treatment_coverage", False)]),
    (16, "people-living-with-hiv-and-deaths", [("SH.HIV.TOTL", "people_living_with_hiv", True),
                                               ("SH.DYN.AIDS.DH", "aids_related_deaths", True)]),
]
WORLD_REGIONS = {"WLD", "EAS", "ECS", "LCN", "MEA", "NAC", "SAS", "SSF"}  # the World Bank's own regions


def get(path):
    req = urllib.request.Request(API + path, headers={"User-Agent": "DataHub (+https://datahub.io)"})
    for attempt in range(5):
        try:
            return json.load(urllib.request.urlopen(req, timeout=120))
        except urllib.error.HTTPError as e:
            if e.code < 500:
                raise  # a refusal, not a dropped connection
            err = e
        except (OSError, ValueError) as e:
            err = e
        time.sleep(5 * (attempt + 1))
    raise err


def licence(db, code):
    found = {}
    for s in get(f"sources/{db}/series/{code}/metadata?format=json")["source"]:
        for c in s["concept"]:
            for v in c["variable"]:
                found.update({m["id"]: m["value"].strip() for m in v["metatype"]})
    assert found.get("License_Type") == "CC BY-4.0", f"{code}: licence is now {found.get('License_Type')!r}"
    return found["IndicatorName"]


def number(v, count):
    v = round(float(v), 2)
    assert v >= 0 and (not count or v == int(v)), v
    return int(v) if v == int(v) else v


def write(name, header, rows):
    with open(DATA / f"{name}.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    print(f"{name}: {len(rows)} rows")


def main():
    places = get("country?format=json&per_page=500")[1]
    names = {p["id"]: p["name"].strip() for p in places}
    countries = {p["id"] for p in places if p["region"]["value"] != "Aggregates"}
    assert len(countries) > 200 and WORLD_REGIONS <= set(names)
    sources = []
    for db, stem, series in GROUPS:
        table, columns = {}, [c for _, c, _ in series]
        for code, col, count in series:
            title = licence(db, code)
            head, rows = get(f"country/all/indicator/{code}?format=json&per_page=30000&source={db}")
            assert head["pages"] == 1 and head["total"] == len(rows), head
            years = set()
            for r in rows:
                iso = r["countryiso3code"]
                if r["value"] is None or (iso not in countries and iso not in WORLD_REGIONS):
                    continue
                v, year = number(r["value"], count), int(r["date"])
                if count and iso in countries:
                    # UNAIDS gives small counts as "fewer than 100/200/500"; the World Bank keeps only the number
                    assert v >= 510 or v in (100, 200, 500), (code, iso, year, v)
                if not count and col != "new_infections_per_1000":
                    assert v <= 100, (code, iso, year, v)
                key = (iso, year)
                assert col not in table.setdefault(key, {}), key
                table[key][col] = v
                years.add(year)
            assert min(years) == (2000 if col == "treatment_coverage" else 1990) and max(years) >= 2024, (code, years)
            sources.append([stem, col, code, title, db, head["lastupdated"], min(years), max(years)])
        order = sorted(table, key=lambda k: (names[k[0]], k[1]))
        rows = [[names[i], i, y, *(table[i, y].get(c, "") for c in columns)] for i, y in order]
        nat = [r for r in rows if r[1] in countries]
        assert len({r[1] for r in nat}) > 130 and len(nat) > 4500, len(nat)
        write(stem, ["country", "country_code", "year", *columns], nat)
        if db == 2:
            write(stem + "-world-regions", ["region", "region_code", "year", *columns], [r for r in rows if r[1] not in countries])
        else:
            world = [r for r in rows if r[1] == "WLD"]  # the World Bank gives no regional sums of these counts
            write(stem + "-world", ["year", *columns], [r[2:] for r in world])
        for c in [c for _, c, count in series if count]:  # countries never add up to more than the world
            for y in {r[2] for r in nat}:
                assert sum(table[i, y].get(c, 0) for i in countries if (i, y) in table) <= table["WLD", y][c], (c, y)
    write("sources", ["file", "column", "series_code", "series_name", "world_bank_database", "last_updated", "first_year", "last_year"], sources)


if __name__ == "__main__":
    main()
