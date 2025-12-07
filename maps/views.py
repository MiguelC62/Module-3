# maps/views.py
import json
from pathlib import Path
from django.conf import settings
from django.http import JsonResponse
from django.shortcuts import render


def map_view(request):
    """Renderiza la página principal con el mapa."""
    return render(request, 'maps/map.html')


# ============================================================
# API: CAPITALS
# ============================================================
def capitals_api(request):
    """Devuelve las capitales desde province_capitals.geojson"""

    path = (
        settings.BASE_DIR
        / "maps"
        / "static"
        / "maps"
        / "geo"
        / "province_capitals.geojson"
    )

    with open(path, encoding="utf-8") as f:
        data = json.load(f)

    features = []

    for f0 in data["features"]:
        p = f0["properties"]
        lon = p.get("longitude")
        lat = p.get("latitude")
        nombre = p.get("nombre", "n/d")

        # Parsear "Provincia (Capital)"
        if "(" in nombre and ")" in nombre:
            provincia = nombre.split("(")[0].strip()
            capital = nombre.split("(")[1].replace(")", "").strip()
        else:
            provincia = nombre
            capital = nombre

        features.append({
            "type": "Feature",
            "geometry": {
                "type": "Point",
                "coordinates": [lon, lat]
            },
            "properties": {
                "nombre": nombre,
                "province": provincia,
                "city": capital,
                "latitude": lat,
                "longitude": lon
            }
        })

    return JsonResponse({"type": "FeatureCollection", "features": features})


# ============================================================
# API: TOPOLOGY
# ============================================================
def topology_api(request):
    """Devuelve la tipología desde typology_simplified.geojson"""

    path = (
        settings.BASE_DIR
        / "maps"
        / "static"
        / "maps"
        / "geo"
        / "typology_simplified.geojson"
    )

    with open(path, encoding="utf-8") as f:
        data = json.load(f)

    features = []

    for f0 in data["features"]:
        p = f0["properties"]

        features.append({
            "type": "Feature",
            "geometry": f0["geometry"],
            "properties": {
                "typology": p.get("typology", "n/d"),
                "tp_local": p.get("tp_local", "n/d"),
                "aod": p.get("AOD", "n/d"),
                "albedo": p.get("albedo", "n/d"),
                "cloudiness": p.get("cloud", "n/d"),
            }
        })

    return JsonResponse({"type": "FeatureCollection", "features": features})
# ============================================================
# Página de estadísticas de tipologías (tp_local)
# ============================================================
def stats_view(request):
    """Renderiza estadísticas simples agrupadas por tp_local."""
    path = (
        settings.BASE_DIR
        / "maps"
        / "static"
        / "maps"
        / "geo"
        / "typology_simplified.geojson"
    )

    with open(path, encoding="utf-8") as f:
        data = json.load(f)

    stats = {}
    for f0 in data["features"]:
        p = f0["properties"]
        tp = p.get("tp_local", "n/d")

        if tp not in stats:
            stats[tp] = {
                "count": 0,
                "sum_aod": 0.0,
                "sum_albedo": 0.0,
                "sum_cloud": 0.0,
            }

        stats[tp]["count"] += 1
        stats[tp]["sum_aod"] += float(p.get("AOD", 0) or 0)
        stats[tp]["sum_albedo"] += float(p.get("albedo", 0) or 0)
        stats[tp]["sum_cloud"] += float(p.get("cloud", 0) or 0)

    # Calcular promedios
    for tp, s in stats.items():
        if s["count"] > 0:
            s["avg_aod"] = s["sum_aod"] / s["count"]
            s["avg_albedo"] = s["sum_albedo"] / s["count"]
            s["avg_cloud"] = s["sum_cloud"] / s["count"]

    context = {"stats": stats}
    return render(request, "maps/stats.html", context)