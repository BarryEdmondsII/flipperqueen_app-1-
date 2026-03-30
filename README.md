# The Flipper Queen — Bid & Contract App

## Setup

### 1. Install Python dependencies
```bash
pip install -r requirements.txt
```

### 2. Set your Anthropic API key
```bash
# Mac/Linux
export ANTHROPIC_API_KEY=your_api_key_here

# Windows
set ANTHROPIC_API_KEY=your_api_key_here
```

Get your API key at: https://console.anthropic.com

### 3. Run the app
```bash
python app.py
```

### 4. Open in browser
Visit: http://localhost:5000

---

## How it works

1. **Client fills out the form** — name, address, bedrooms, bathrooms, bonus rooms, travel, duration, furniture notes
2. **Bid calculates live** — using the 2026 Price List pricing logic
3. **Submit** — AI generates a personalized proposal letter from Barry
4. **Download Contract** — fills in the 4-page Flipper Queen Interior Design Agreement PDF with all client details and the calculated costs

## Pricing Logic (2026 Price List)

| Configuration | Base Price |
|---|---|
| 2 bed / 2–3 bath | $17,850 |
| 3 bed / 2–3 bath | $20,850 |
| 4 bed / 2–3 bath | $23,850 |
| 5 bed / 2–3 bath | $26,850 |

**Add-ons:** +$3,000 each (Family Room, Second Dining Room, Loft, Backyard, Studio, Library)  
**Travel within CA 300+ mi:** +$500  
**Out of state:** +$1,500  
**Extra days (over 4):** +$500/day  
**Tax:** 8.75%

## Payment Schedule
- First installment: 70% (due before project begins)
- Second installment: 30% (due at project completion)
- Of total, $5,850 is fixed (design fee $3,850 + moving/handyman $2,000)

## Contact
Barry | Warehouse Manager | The Flipper Queen  
808-722-4031 | Barry@theflipperqueen.com  
325 S. Schnoor Ave. Unit #105, Madera, CA 93637
