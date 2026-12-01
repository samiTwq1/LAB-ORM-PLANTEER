from django.urls import path
from . import views

app_name = "plants"

urlpatterns = [
    path("all/", views.all_plants, name="all_plants"),
    path("new/", views.add_plant, name="add_plant"),
    path("search/", views.search, name="search"),
    path("<int:plant_id>/detail/", views.plant_detail, name="plant_detail"),
    path("<int:plant_id>/update/", views.update_plant, name="update_plant"),
    path("<int:plant_id>/delete/", views.delete_plant, name="delete_plant"),
    path("<int:plant_id>/comment/add/", views.add_comment, name="add_comment"),
    path("country/<int:country_id>/", views.country_plants, name="country_plants"),
]