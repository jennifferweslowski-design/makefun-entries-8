import json
import math
import os


def mean(values):
    return sum(values) / len(values) if values else 0.0


def score_game(game):
    visits = game.get("visits", 0)
    if visits >= 25000:
        return None
    daily = [float(v) for v in game.get("daily_visits", [])]
    if len(daily) < 7:
        return None
    recent = daily[-7:]
    earlier = daily[-14:-7] if len(daily) >= 14 else daily[:-7]
    recent_mean = mean(recent)
    earlier_mean = mean(earlier) if earlier else recent_mean
    last_three = mean(daily[-3:])
    growth = (recent_mean + 5.0) / (earlier_mean + 5.0)
    acceleration = (last_three + 5.0) / (recent_mean + 5.0)
    fav_rate = game.get("favorites", 0) / max(1, visits)
    session = float(game.get("avg_session_min", 0))
    age = float(game.get("days_since_release", 60))
    spike_share = max(recent) / max(1.0, sum(recent))
    rising_days = sum(1 for a, b in zip(daily, daily[1:]) if b > a)
    rising_share = rising_days / max(1, len(daily) - 1)
    zero_share = sum(1 for v in daily if v == 0) / len(daily)
    floor_recent = min(recent)

    score = 0.0
    score += 1.15 * math.log1p(recent_mean)
    score += 0.85 * math.log1p(earlier_mean)
    score += 1.35 * math.log(max(0.2, growth))
    score += 2.3 * math.log(max(0.2, acceleration))
    score += 16.0 * min(fav_rate, 0.15)
    score += 0.13 * min(session, 30.0)
    score += 2.6 * rising_share
    score -= 1.9 * math.log1p(age) / math.log(10)
    score -= 0.35 * math.log1p(visits) / math.log(10)
    score -= 2.2 * max(0.0, spike_share - 0.35)
    score -= 3.4 * zero_share
    score += 0.55 * math.log1p(floor_recent) / math.log(10)
    # A breakout needs enough current traffic to plausibly reach 100k in 30 days.
    if recent_mean < 120 and growth < 3.0:
        score -= 2.0
    return score


def rank_snapshot(snapshot):
    scored = []
    for game in snapshot.get("games", []):
        value = score_game(game)
        if value is not None:
            scored.append((value, game["id"]))
    scored.sort(reverse=True)
    picks = [game_id for value, game_id in scored[:10] if value >= 16.2]
    return {"ranked": picks}


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    for name in sorted(os.listdir(input_dir)):
        if not name.endswith(".in"):
            continue
        with open(os.path.join(input_dir, name), encoding="utf-8") as handle:
            snapshot = json.load(handle)
        answer = rank_snapshot(snapshot)
        out_name = name[:-3] + ".out"
        with open(os.path.join(output_dir, out_name), "w", encoding="utf-8") as handle:
            json.dump(answer, handle)


if __name__ == "__main__":
    main()
