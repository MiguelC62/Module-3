# Overview

This project is a web application built with Django to explore climate typologies in Argentina using an interactive map. The app allows users to click on regions of the map to view detailed information such as latitude, longitude, aerosol optical depth (AOD), albedo, cloudiness, and climate typology.  

To run the app locally, start the Django development server with: python manage.py runserver
Then open your browser and go to `http://127.0.0.1:8000/` to see the first page.  

The purpose of this software is to practice building interactive web applications, combining geospatial data visualization with database integration, and to improve skills in Python, Django, and mapping libraries.  


[Software Demo Video](https://youtu.be/pYd4A_ZX0UM)

# Web Pages

- **Home Page (Typology Map):**  
  Displays an interactive Leaflet.js map with the `typology_simplified.geojson` layer. When clicking on a region, a popup shows latitude, longitude, AOD, albedo, cloudiness, and typology values.  

- **Province Capitals Page:**  
  Shows markers for each provincial capital using the `province_capitals.geojson` layer. Clicking a marker displays the province name and coordinates.  

Users can switch between the typology map and the capitals map using a dropdown menu. The app dynamically loads GeoJSON layers and generates popups with data stored in the SQLite database.

# Development Environment

- **Framework:** Django  
- **Programming Language:** Python  
- **Database:** SQLite (for provinces and typology values)  
- **Libraries:**  
  - Leaflet.js for interactive maps  
  - QGIS (used to export GeoJSON layers)  

# Useful Websites

* [Django Documentation](https://docs.djangoproject.com/)  
* [Leaflet.js Documentation](https://leafletjs.com/)  
* [QGIS Documentation](https://qgis.org/en/docs/)  

# Future Work

* Improve styling and user interface for better usability.  
* Add more layers with additional climate or geographic data.  
* Implement search and filter options for provinces and typologies.  
