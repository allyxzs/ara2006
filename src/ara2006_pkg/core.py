"""ARA 2006 — Self-Driving Sensor Lab. Local-first, standard library only."""
import math

DEMO = {'lidar_m': 120, 'camera_m': 80, 'radar_m': 160, 'fov_deg': 120, 'rain_pct': 30, 'darkness_pct': 40, 'objects': 25}


def clamp(v, lo, hi):
    return max(lo, min(hi, v))


def m(key, value, unit):
    return {"key": key, "value": round(value + 1e-9, 2), "unit": unit}


def result(metrics, warnings, verdict):
    return {"metrics": metrics, "warnings": warnings, "verdict": verdict}


def compute(inp):
    if inp["lidar_m"] <= 0 or inp["camera_m"] <= 0 or inp["radar_m"] <= 0:
        raise ValueError("sensor ranges must be positive")
    lidar = inp["lidar_m"] * (1 - inp["rain_pct"] / 100 * 0.45)
    camera = inp["camera_m"] * (1 - inp["rain_pct"] / 100 * 0.35) * (1 - inp["darkness_pct"] / 100 * 0.4)
    radar = inp["radar_m"] * (1 - inp["rain_pct"] / 100 * 0.08)
    fused = 0.4 * lidar + 0.3 * camera + 0.3 * radar
    coverage = clamp(inp["fov_deg"] / 360 * 100 + 18, 0, 100)
    blind = clamp(100 - coverage + max(0, inp["objects"] - 40) * 0.1, 0, 100)
    shortest = min(lidar, camera, radar)
    redundancy = shortest / max(lidar, camera, radar)
    confidence = clamp(45 + redundancy * 40 - inp["rain_pct"] * 0.18 - inp["darkness_pct"] * 0.08, 0, 100)
    detection = fused * confidence / 100
    warnings = []
    if inp["rain_pct"] >= 40: warnings.append("rain")
    if blind >= 25: warnings.append("blind")
    if camera < lidar * 0.7: warnings.append("camera_short")
    verdict = "strong" if confidence >= 70 else "degraded" if confidence >= 50 else "weak"
    return result([m("fused_range_m", fused, "m"), m("coverage_pct", coverage, "%"), m("blind_spot_pct", blind, "%"),
                   m("confidence_pct", confidence, "%"), m("redundancy", redundancy, ""), m("detection_m", detection, "m")], warnings, verdict)


def chart_svg():
    """Deterministic bar chart of the demo metrics."""
    r = compute(DEMO)
    mx = max([1.0] + [x["value"] for x in r["metrics"]])
    s = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 420"><rect width="760" height="420" fill="#070b14"/>']
    s.append('<text x="36" y="46" font-family="sans-serif" font-size="24" font-weight="bold" fill="#eef4ff">ARA 2006 — Self-Driving Sensor Lab</text>')
    for i, mt in enumerate(r["metrics"]):
        y = 80 + i * 52
        w = max(2.0, mt["value"] / mx * 430)
        s.append(f'<text x="36" y="{y + 20}" font-family="sans-serif" font-size="15" fill="#a9bcd4">{mt["key"]}</text>')
        s.append(f'<rect x="250" y="{y}" width="{w:.2f}" height="26" rx="8" fill="#fb923c"/>')
        s.append(f'<text x="{262 + w:.2f}" y="{y + 20}" font-family="sans-serif" font-size="15" fill="#eef4ff">{mt["value"]:.2f} {mt["unit"]}</text>')
    s.append("</svg>")
    return "\n".join(s) + "\n"
