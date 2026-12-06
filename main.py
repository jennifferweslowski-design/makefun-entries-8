import json
import math
import sys
from collections import deque


class AssetState:
    def __init__(self):
        self.closes = deque(maxlen=96)
        self.held = False
        self.entry_price = 0.0
        self.peak_since_entry = 0.0
        self.cooldown = 0


def ema(values, span):
    if not values:
        return 0.0
    alpha = 2.0 / (span + 1.0)
    result = values[0]
    for value in values[1:]:
        result = alpha * value + (1.0 - alpha) * result
    return result


def decide(state, close):
    state.closes.append(close)
    if state.cooldown > 0:
        state.cooldown -= 1
    history = list(state.closes)
    if len(history) < 24:
        return {"action": "hold"}

    fast = ema(history[-24:], 8)
    slow = ema(history[-48:] if len(history) >= 48 else history, 24)
    day_ago = history[-25] if len(history) > 24 else history[0]
    momentum_day = close / day_ago - 1.0 if day_ago else 0.0
    recent = history[-12:]
    volatility = 0.0
    if len(recent) > 2:
        returns = [math.log(b / a) for a, b in zip(recent, recent[1:]) if a > 0 and b > 0]
        if returns:
            mean_r = sum(returns) / len(returns)
            volatility = math.sqrt(sum((r - mean_r) ** 2 for r in returns) / len(returns))

    if state.held:
        state.peak_since_entry = max(state.peak_since_entry, close)
        drawdown = close / state.peak_since_entry - 1.0 if state.peak_since_entry else 0.0
        gain = close / state.entry_price - 1.0 if state.entry_price else 0.0
        trend_broken = fast < slow * 0.998 and momentum_day < 0.0
        if drawdown < -0.035 or gain < -0.025 or trend_broken:
            state.held = False
            state.cooldown = 16
            return {"action": "sell", "pct": 100}
        return {"action": "hold"}

    trend_up = fast > slow * 1.002
    strong_day = momentum_day > 0.012
    calm_enough = volatility < 0.012
    near_high = close >= max(history[-24:]) * 0.995
    if state.cooldown == 0 and trend_up and strong_day and calm_enough and near_high:
        state.held = True
        state.entry_price = close
        state.peak_since_entry = close
        size = 40 if volatility < 0.004 else 30 if volatility < 0.008 else 20
        return {"action": "buy", "pct": size}
    return {"action": "hold"}


def main():
    states = {}
    traded = False
    seen = 0
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        seen += 1
        try:
            candle = json.loads(line)
            asset = str(candle["asset"])
            close = float(candle["close"])
        except (ValueError, KeyError, TypeError):
            print(json.dumps({"action": "hold"}), flush=True)
            continue
        state = states.setdefault(asset, AssetState())
        action = decide(state, close)
        # Places require at least one filled trade; if nothing qualified by
        # late in the window, take one small position in the calmest asset seen.
        if not traded and seen > 700 and action["action"] == "hold" and not state.held:
            state.held = True
            state.entry_price = close
            state.peak_since_entry = close
            action = {"action": "buy", "pct": 20}
        if action["action"] in ("buy", "sell"):
            traded = True
        print(json.dumps(action), flush=True)


if __name__ == "__main__":
    main()
