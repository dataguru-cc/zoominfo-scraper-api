# ZoomInfo Scraper API

Scrape ZoomInfo with a JSON API. This repo has working Python examples for DataGuru's ZoomInfo scraper API: ZoomInfo Company Search.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0031 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## ZoomInfo APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [ZoomInfo Company Search](#zoominfo-company-search) | Search ZoomInfo by company name or keyword and get the top matching companies with their ZoomInfo IDs, profile URLs, websites, logos and headquarters, plus the top matching people with job titles and employers. | $0.0031 | [https://dataguru.cc/apis/zoominfo-company-search/](https://dataguru.cc/apis/zoominfo-company-search/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/zoominfo-scraper-api.git
cd zoominfo-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py zoominfo-company-search
```

## Examples

Every example covers all 1 ZoomInfo API. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O zoominfo.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### ZoomInfo Company Search

Search ZoomInfo by company name or keyword and get the top matching companies with their ZoomInfo IDs, profile URLs, websites, logos and headquarters, plus the top matching people with job titles and employers.

- Endpoint: `POST https://api.dataguru.cc/api/v1/zoominfo/companies/search`
- Price: $0.0031 per successful request ($3.10 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/zoominfo-company-search/
- Documentation: https://dataguru.cc/documentation/zoominfo-company-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `query` | string | yes | Company name or keywords, e.g. "stripe" |

**Response fields:** `query`, `results_count`, `results`, `people_count`, `people`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/zoominfo/companies/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "stripe"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "query": "stripe",
  "results_count": 3,
  "results": [
    {
      "position": 1,
      "company_id": "352810353",
      "name": "Stripe",
      "full_name": "Stripe",
      "url": "https://www.zoominfo.com/c/stripe/352810353",
      "website": "https://www.stripe.com",
      "domain": "stripe.com",
      "logo": "https://res.cloudinary.com/zoominfo-com/image/upload/w_120,h_120,c_fit/stripe.com",
      "headquarters": {
        "city": "South San Francisco",
        "state": "California",
        "country": "United States",
        "full": "South San Francisco, California, United States"
      }
    },
    {
      "position": 2,
      "company_id": "114950597",
      "name": "Stripe-a-Zone",
      "full_name": "Stripe-a-Zone Inc",
      "url": "https://www.zoominfo.com/c/stripe-a-zone-inc/114950597",
      "website": "https://www.stripe-a-zone.com",
      "domain": "stripe-a-zone.com",
      "logo": "https://res.cloudinary.com/zoominfo-com/image/upload/w_120,h_120,c_fit/stripe-a-zone.com",
      "headquarters": {
        "city": "Grand Prairie",
        "state": "Texas",
        "country": "United States",
        "full": "Grand Prairie, Texas, United States"
      }
    },
    {
      "position": 3,
      "company_id": "5000200139",
      "name": "Stripes Beauty",
      "full_name": "Stripes Beauty",
      "url": "https://www.zoominfo.com/c/stripes-beauty/5000200139",
      "website": "https://www.stripesbeauty.com",
      "domain": "stripesbeauty.com",
      "logo": "https://res.cloudinary.com/zoominfo-com/image/upload/w_120,h_120,c_fit/stripesbeauty.com",
      "headquarters": {
        "city": "Beverly Hills",
        "state": "California",
        "country": "United States",
        "full": "Beverly Hills, California, United States"
      }
    }
  ],
  "people_count": 3,
  "people": [
    {
      "position": 1,
      "person_id": "816280103",
      "name": "Tim Stripe",
      "first_name": "Tim",
      "last_name": "Stripe",
      "job_title": "Co President",
      "company_name": "Grand Pacific Resorts",
      "country": "United States",
      "picture": null,
      "url": "https://www.zoominfo.com/p/Tim-Stripe/816280103"
    },
    {
      "position": 2,
      "person_id": "10087423374",
      "name": "Chris Stripe",
      "first_name": "Chris",
      "last_name": "Stripe",
      "job_title": "Chief Executive Officer",
      "company_name": "Guthrie County Hospital",
      "country": "United States",
      "picture": null,
      "url": "https://www.zoominfo.com/p/Chris-Stripe/10087423374"
    },
    {
      "position": 3,
      "person_id": "17435815619",
      "name": "Diane Stripe",
      "first_name": "Diane",
      "last_name": "Stripe",
      "job_title": "President",
      "company_name": "Mahwah Museum",
      "country": "United States",
      "picture": null,
      "url": "https://www.zoominfo.com/p/Diane-Stripe/17435815619"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "ZoomInfo Company Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
