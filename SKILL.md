---
name: currency-converter
description: "Real-time currency converter for KRW to USD/CNY. Use this skill whenever the user mentions currency conversion, exchange rates, asks about how much something costs in dollars or yuan, enters a number and wants to know the equivalent in other currencies, or discusses prices across countries. Also trigger when the user types a number followed by '원', '달러', '위안', or currency codes like KRW, USD, CNY. Even casual mentions like '이거 달러로 얼마야?' or '환율' should trigger this skill."
---

# Currency Converter

Convert Korean Won (KRW) to US Dollar (USD) and Chinese Yuan (CNY) using real-time exchange rates.

## How it works

When the user provides a number (with or without a currency unit), fetch the latest exchange rate from a free API and display the conversion result.

## Conversion Script

Run the bundled script to fetch real-time rates and convert:

```bash
python <skill-path>/scripts/convert.py <amount> [--from <currency>]
```

- `<amount>`: The number to convert (commas are OK, e.g. `50,000`)
- `--from`: Source currency code (default: KRW). Supports KRW, USD, CNY.

The script outputs a formatted result with all three currencies.

## Interpreting User Input

Users may express amounts in various ways. Here's how to interpret them:

| User says | Interpret as |
|-----------|-------------|
| `50000` or `5만원` | 50,000 KRW |
| `100달러` or `$100` | 100 USD |
| `200위안` or `¥200` | 200 CNY |
| `환율` or `환율 알려줘` | Show current exchange rates (use amount=1 for each currency) |

For Korean number expressions:
- `만` = 10,000 (e.g., `5만` = 50,000)
- `억` = 100,000,000 (e.g., `1억` = 100,000,000)

## Output Format

Present results in a clean, readable format:

```
💱 환율 변환 결과
━━━━━━━━━━━━━━━━━━
  🇰🇷  50,000 KRW (원)
  🇺🇸  $36.23 USD (달러)
  🇨🇳  ¥263.15 CNY (위안)
━━━━━━━━━━━━━━━━━━
📅 기준: 2026-03-17 실시간 환율
```

If the API call fails (no internet, API down), inform the user and suggest trying again later. Do not use hardcoded fallback rates — stale rates are worse than no rates because they silently give wrong answers.
