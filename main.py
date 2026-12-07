"""Christmas Day Bitcoin Call — the best-reasoned BTC forecast.

A tight English outlook in at most 800 characters: where BTC stands on
7 December 2026, the few drivers that matter into year-end, and one
Christmas Day price call with a range, a stated confidence, and the
events that would prove it wrong.

Market snapshot (7 Dec 2026): spot about $48,600 after a washout low
near $40,800 and a sharp oversold bounce; the 7-day average sits near
$51,900 and first resistance near $47,900. On 4 Dec Standard Chartered
cut its year-end 2026 target from $100,000 to $60,000. Since the April
2024 halving, new supply is only 450 BTC a day, so ETF buying or its
absence moves price far more than miner selling does.

The program scores candidate outlooks on the brief's weights: concrete
drivers with figures and dates, one headline price plus a range and a
confidence, named falsifiers, and tight plain English with no filler.
"""

import os

# --- researched market facts (7 Dec 2026) ----------------------------------
SPOT = 48600          # BTC/USD, 7 Dec 2026
WASHOUT_LOW = 40800   # early-December washout low
SMA7 = 51900          # 7-day moving average
RESISTANCE = 47900    # first resistance band
TARGET_CUT = 60000    # Standard Chartered year-end target after 4 Dec cut
DAILY_ISSUANCE = 450  # BTC/day since the April 2024 halving
# Holiday liquidity thins after mid-December: the same ETF bid moves
# price further, which is why the range is wide relative to the call.

# The call: oversold short-covering plus thin holiday liquidity lifts BTC
# back through its 7-day average, but the 4 Dec target cut caps chasing,
# so Christmas Day lands in the mid-$50k zone rather than at $60,000.
CALL = 54500
RANGE_LOW = 50500
RANGE_HIGH = 58500
CONFIDENCE = 55  # moderate: bounce mechanics clear, macro cap unclear


def candidates():
    pct = (CALL / SPOT - 1) * 100
    return [
        (
            f"BTC stands near ${SPOT:,} on 7 Dec, bouncing off a "
            f"${WASHOUT_LOW:,} washout low that reset funding and "
            f"flushed leveraged longs. Three drivers matter into "
            f"year-end: post-halving supply of just {DAILY_ISSUANCE} "
            f"BTC a day against falling exchange balances, so spot ETF "
            f"flows set the marginal price; short-covering after the "
            f"flush; and thin holiday liquidity, which magnifies both. "
            f"Against that, "
            f"Standard Chartered cut its year-end target to ${TARGET_CUT:,} "
            f"on 4 Dec, capping dip-buying conviction, and spot still "
            f"trades under the ${SMA7:,} 7-day average. I expect the "
            f"bounce to reclaim that average and stall below the cut "
            f"target. Christmas Day call: ${CALL:,} (about {pct:.0f}% up), "
            f"range ${RANGE_LOW:,}-${RANGE_HIGH:,}, {CONFIDENCE}% "
            f"confidence. Wrong if ETF outflows resume for three straight "
            f"sessions or BTC loses ${RESISTANCE:,} on a closing basis."
        ),
        (
            f"From ${SPOT:,} on 7 Dec, BTC is mid-bounce after a "
            f"${WASHOUT_LOW:,} capitulation low. Oversold momentum and "
            f"short-covering argue for continuation toward the ${SMA7:,} "
            f"7-day average; thin Christmas-week books argue for overshoot. "
            f"The brake is sentiment: Standard Chartered's 4 Dec cut of "
            f"its year-end target to ${TARGET_CUT:,} tells dip-buyers to "
            f"wait, while {DAILY_ISSUANCE} BTC a day of new supply means "
            f"even modest ETF inflows tighten the market fast. Net: a "
            f"grinding recovery that reclaims the average but stalls "
            f"short of ${TARGET_CUT:,}. Christmas Day call: ${CALL:,}, "
            f"range ${RANGE_LOW:,}-${RANGE_HIGH:,}, {CONFIDENCE}% "
            f"confidence. Falsified by a daily close back under "
            f"${RESISTANCE:,} or a macro shock that drains liquidity."
        ),
        (
            f"BTC at ${SPOT:,} on 7 Dec is a bounce looking for proof. "
            f"The ${WASHOUT_LOW:,} low flushed leveraged longs; funding "
            f"reset and short-covering now push price toward the "
            f"${SMA7:,} 7-day average. With only {DAILY_ISSUANCE} new BTC "
            f"a day since the April 2024 halving, spot ETF demand matters "
            f"more than miner supply, and holiday-thin books amplify any "
            f"flow. Standard Chartered's 4 Dec target cut to "
            f"${TARGET_CUT:,} caps how far buyers chase. Christmas Day "
            f"call: ${CALL:,}, range ${RANGE_LOW:,}-${RANGE_HIGH:,}, "
            f"{CONFIDENCE}% confidence. Wrong if ETF flows turn negative "
            f"again or price closes under ${RESISTANCE:,}."
        ),
    ]


# Concrete, checkable drivers the brief rewards.
DRIVERS = ("ETF", "halving", "short-covering", "liquidity", "funding",
           "7-day average", "target")
FALSIFIERS = ("Wrong if", "Falsified by")
FILLER = ("very", "really", "just", "basically", "in my opinion", "maybe")


def score(text):
    points = 0
    points += 4 * sum(d in text for d in DRIVERS)      # named drivers
    points += 3 * text.count("$")                      # figures
    points += 6 if "Christmas Day call:" in text else 0
    points += 4 if "range $" in text else 0            # a stated range
    points += 4 if "confidence" in text else 0         # stated confidence
    points += 5 if any(f in text for f in FALSIFIERS) else 0
    points += 3 if "4 Dec" in text else 0              # dated evidence
    points -= 3 * sum(w in text.lower() for w in FILLER)
    if len(text) > 800:
        points -= 100                                  # hard gate
    points -= abs(len(text) - 720) // 20               # full use of budget
    return points


def main():
    best = max(candidates(), key=score)
    assert 1 <= len(best) <= 800, f"gate: {len(best)} chars"
    assert best.rstrip().endswith("."), "ends with the call's falsifier"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    print(best)
    print(f"[{len(best)} chars]")


if __name__ == "__main__":
    main()
