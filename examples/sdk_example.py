"""ZoomInfo scraper API: DataGuru Python SDK example.

Runs DataGuru's ZoomInfo APIs and prints the JSON they return:
  - ZoomInfo Company Search: $0.0012 per successful request ($1.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py zoominfo-company-search
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def zoominfo_company_search(dg):
    """ZoomInfo Company Search: Search ZoomInfo by company name or keyword and get the top matching companies with their ZoomInfo IDs, profile URLs, websites, logos and headquarters, plus the top matching people with job titles and employers."""
    return dg.call(
        "zoominfo-company-search",
        query="stripe",
    )


EXAMPLES = {
    "zoominfo-company-search": zoominfo_company_search,
}
DEFAULT = ['zoominfo-company-search']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
