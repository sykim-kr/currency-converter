# Currency Converter - Claude Code Skill

Real-time currency converter for KRW, USD, and CNY using live exchange rates.

## Installation

Add this skill to your Claude Code project:

```bash
claude skill add --url https://github.com/sykim-kr/currency-converter
```

## Usage

Once installed, simply ask Claude Code about currency conversion in natural language:

- `5만원 달러로 얼마야?`
- `100달러가 원화로 얼마인지 알려줘`
- `지금 환율 어때?`
- `200위안 원화로`

## Supported Currencies

| Currency | Code | Symbols |
|----------|------|---------|
| Korean Won | KRW | ₩, 원 |
| US Dollar | USD | $, 달러 |
| Chinese Yuan | CNY | ¥, 위안 |

## CLI Script

You can also use the conversion script directly:

```bash
python scripts/convert.py 50000 --from KRW
python scripts/convert.py 100 --from USD
python scripts/convert.py 200 --from CNY --json
```

## Output Example

```
💱 환율 변환 결과
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  🇰🇷  50,000 KRW (원)
  🇺🇸  $36.23 USD (달러)
  🇨🇳  ¥263.15 CNY (위안)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📅 기준: 2026-03-17 14:30 실시간 환율
```

## API

Exchange rates are fetched from [ExchangeRate-API](https://open.er-api.com/) (free, no API key required).

## License

MIT
