document.addEventListener('DOMContentLoaded', function () {
  // ---------------------------------------------------------
  // Inicializar mapa
  // ---------------------------------------------------------
  var map = L.map('map').setView([-34.0, -64.0], 4);

  L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
    maxZoom: 19,
    attribution: '© OpenStreetMap contributors',
  }).addTo(map);

  // ---------------------------------------------------------
  // Declarar capas
  // ---------------------------------------------------------
  var typologyLayer = L.layerGroup();
  var capitalsLayer = L.layerGroup();

  // ---------------------------------------------------------
  // Función de apoyo para parsear "Provincia (Capital)"
  // ---------------------------------------------------------
  function parseName(fullName) {
    const match = fullName.match(/^(.+?)\s*\((.+)\)$/);
    if (!match) {
      return {
        provincia: fullName.trim(),
        capital: fullName.trim(),
      };
    }
    return {
      provincia: match[1].trim(),
      capital: match[2].trim(),
    };
  }

  // ---------------------------------------------------------
  // 🔷 CARGAR TOPOLOGÍA
  // ---------------------------------------------------------
  fetch('/api/topology/')
    .then((resp) => resp.json())
    .then((data) => {
      function style(feature) {
        const t = feature.properties.tp_local;

        const colorMap = {
          1: '#1f77b4',
          2: '#ff7f0e',
          3: '#2ca02c',
          4: '#d62728',
          5: '#9467bd',
        };

        return {
          color: '#000000', // borde negro fino
          weight: 0.5,
          fillColor: colorMap[t] || '#cccccc', // gris si no existe
          fillOpacity: 0.55,
        };
      }

      function onEachFeature(feature, layer) {
        let p = feature.properties || {};

        let popup = `
          <b>Tipología:</b> ${p.tp_local || 'n/d'}<br>
          <b>Nubosidad:</b> ${p.cloudiness || 'n/d'}<br>
          <b>AOD:</b> ${p.aod || 'n/d'}<br>
          <b>Albedo:</b> ${p.albedo || 'n/d'}
        `;

        layer.bindPopup(popup);
      }

      L.geoJSON(data, {
        style: style,
        onEachFeature: onEachFeature,
      }).addTo(typologyLayer);
    })
    .catch((err) => console.error('Error loading topology:', err));

  // ---------------------------------------------------------
  // 🔵 CARGAR CAPITALES
  // ---------------------------------------------------------
  fetch('/api/capitals/')
    .then((resp) => resp.json())
    .then((data) => {
      L.geoJSON(data, {
        pointToLayer: function (feature, latlng) {
          const props = feature.properties;

          const parsed = parseName(props.nombre);

          const popup = `
            <b>Provincia:</b> ${parsed.provincia}<br>
            <b>Capital:</b> ${parsed.capital}<br>
            <b>Latitud:</b> ${props.latitude}<br>
            <b>Longitud:</b> ${props.longitude}
          `;

          return L.marker(latlng).bindPopup(popup);
        },
      }).addTo(capitalsLayer);
    })
    .catch((err) => console.error('Error loading capitals:', err));

  // ---------------------------------------------------------
  // 🔧 Control de capas (permite ver ambas a la vez)
  // ---------------------------------------------------------
  var baseMaps = {};
  var overlayMaps = {
    Tipologías: typologyLayer,
    Capitales: capitalsLayer,
  };

  L.control.layers(baseMaps, overlayMaps, { collapsed: false }).addTo(map);

  // Mostrar tipologías por defecto
  typologyLayer.addTo(map);
});
