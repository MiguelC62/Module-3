# maps/management/commands/import_capitals.py
import json
from django.core.management.base import BaseCommand
from django.conf import settings
from pathlib import Path
from maps.models import Capital

class Command(BaseCommand):
    help = 'Import capitals from a GeoJSON file into the Capital model'

    def add_arguments(self, parser):
        parser.add_argument('geojson_path', nargs='?', type=str,
                            help='Path to the GeoJSON file (default: ./maps/static/maps/geo/province_capitals.geojson)')

    def handle(self, *args, **options):
        default_path = Path(settings.BASE_DIR) / 'maps' / 'static' / 'maps' / 'geo' / 'province_capitals.geojson'
        geojson_path = Path(options['geojson_path']) if options.get('geojson_path') else default_path

        if not geojson_path.exists():
            self.stderr.write(self.style.ERROR(f'GeoJSON not found: {geojson_path}'))
            return

        with open(geojson_path, encoding='utf-8') as f:
            data = json.load(f)

        features = data.get('features', [])
        count = 0
        for feat in features:
            props = feat.get('properties', {})
            # try to get coords either from geometry or properties
            geom = feat.get('geometry') or {}
            lon = lat = None
            if geom.get('type') == 'Point' and geom.get('coordinates'):
                coords = geom.get('coordinates')
                if len(coords) >= 2:
                    lon, lat = coords[0], coords[1]
            # fallback to properties
            if lat is None:
                lat = props.get('latitude') or props.get('lat') or props.get('y')
            if lon is None:
                lon = props.get('longitude') or props.get('lon') or props.get('x')

            # name / province keys
            name = props.get('nombre') or props.get('name') or props.get('city') or props.get('capital') or props.get('nombre_cap')
            province = props.get('provincia') or props.get('province') or props.get('prov')

            if name is None or lat is None or lon is None:
                # skip invalid
                continue

            # Convert numeric types if necessary
            try:
                lat_f = float(lat)
                lon_f = float(lon)
            except Exception:
                continue

            Capital.objects.update_or_create(
                city=name,
                defaults={
                    'province': province or '',
                    'latitude': lat_f,
                    'longitude': lon_f,
                    'typology': props.get('typology') or props.get('TIPO') or '',
                    'aod': props.get('aod'),
                    'albedo': props.get('albedo'),
                    'cloudiness': props.get('cloudiness') or props.get('nubosidad'),
                }
            )
            count += 1

        self.stdout.write(self.style.SUCCESS(f'Imported/updated {count} capitals from {geojson_path}'))
