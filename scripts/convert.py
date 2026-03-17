#!/usr/bin/env python3
"""
Currency converter using free exchange rate API.
Converts between KRW, USD, and CNY with real-time rates.
"""

import argparse
import json
import sys
import urllib.request
import urllib.error
from datetime import datetime


API_URL = "https://open.er-api.com/v6/latest/{base}"

SUPPORTED = {"KRW", "USD", "CNY"}

SYMBOLS = {
    "KRW": ("🇰🇷", "₩", "원"),
    "USD": ("🇺🇸", "$", "달러"),
    "CNY": ("🇨🇳", "¥", "위안"),
}


def fetch_rates(base: str) -> dict:
    """Fetch latest exchange rates from API."""
    url = API_URL.format(base=base)
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "CurrencyConverter/1.0"})
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except urllib.error.URLError as e:
        print(f"ERROR: API 호출 실패 - {e}", file=sys.stderr)
        sys.exit(1)
    except json.JSONDecodeError:
        print("ERROR: API 응답 파싱 실패", file=sys.stderr)
        sys.exit(1)

    if data.get("result") != "success":
        print(f"ERROR: API 오류 - {data.get('error-type', 'unknown')}", file=sys.stderr)
        sys.exit(1)

    return data["rates"]


def parse_amount(raw: str) -> float:
    """Parse amount string, handling commas."""
    cleaned = raw.replace(",", "").replace("_", "")
    try:
        return float(cleaned)
    except ValueError:
        print(f"ERROR: '{raw}'은(는) 유효한 숫자가 아닙니다.", file=sys.stderr)
        sys.exit(1)


def format_amount(amount: float, currency: str) -> str:
    """Format amount with currency symbol."""
    flag, symbol, name = SYMBOLS[currency]
    if currency == "KRW":
        return f"  {flag}  {amount:,.0f} {currency} ({name})"
    else:
        return f"  {flag}  {symbol}{amount:,.2f} {currency} ({name})"


def convert(amount: float, from_currency: str) -> dict:
    """Convert amount from one currency to all supported currencies."""
    rates = fetch_rates(from_currency)
    results = {}
    for curr in SUPPORTED:
        if curr == from_currency:
            results[curr] = amount
        else:
            rate = rates.get(curr)
            if rate is None:
                print(f"ERROR: {curr} 환율을 찾을 수 없습니다.", file=sys.stderr)
                sys.exit(1)
            results[curr] = amount * rate
    return results


def main():
    parser = argparse.ArgumentParser(description="Currency converter (KRW/USD/CNY)")
    parser.add_argument("amount", help="Amount to convert (commas OK)")
    parser.add_argument("--from", dest="from_currency", default="KRW",
                        choices=["KRW", "USD", "CNY"],
                        help="Source currency (default: KRW)")
    parser.add_argument("--json", dest="output_json", action="store_true",
                        help="Output as JSON")
    args = parser.parse_args()

    amount = parse_amount(args.amount)
    from_curr = args.from_currency.upper()

    results = convert(amount, from_curr)

    if args.output_json:
        output = {
            "from": from_curr,
            "amount": amount,
            "conversions": results,
            "timestamp": datetime.now().isoformat(),
        }
        print(json.dumps(output, ensure_ascii=False, indent=2))
    else:
        now = datetime.now().strftime("%Y-%m-%d %H:%M")
        print()
        print("💱 환율 변환 결과")
        print("━" * 30)
        # Show source currency first, then others
        order = [from_curr] + [c for c in ["KRW", "USD", "CNY"] if c != from_curr]
        for curr in order:
            print(format_amount(results[curr], curr))
        print("━" * 30)
        print(f"📅 기준: {now} 실시간 환율")
        print()


if __name__ == "__main__":
    main()
