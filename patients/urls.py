# patients/urls.py
from django.urls import path
from . import views

app_name = "patients"

urlpatterns = [
    path("", views.dashboard, name="dashboard"),

    path("patients/", views.patient_list, name="patient_list"),
    path("patients/add/", views.patient_create, name="patient_create"),
    path("patients/<int:pk>/", views.patient_detail, name="patient_detail"),
    path("patients/<int:pk>/edit/", views.patient_update, name="patient_update"),

    path("patients/map/", views.patient_map, name="patient_map"),
    path("api/patients/locations/", views.patient_locations_api, name="patient_locations_api"),

    # endpoint ที่ IoT จะยิงมาอัปเดตตำแหน่ง
    path("api/patients/update-location/", views.update_patient_location, name="update_patient_location"),

    path("patients/<int:pk>/triage/new/", views.triage_create, name="triage_create"),
]
