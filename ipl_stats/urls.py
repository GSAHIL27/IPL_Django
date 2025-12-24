from django.urls import path
from . import views

urlpatterns = [
    # APIs
    path('matches-per-year/', views.matches_per_year),
    path('matches-won-per-team-year/', views.matches_won_per_team_year),
    path('extra-runs-2016/', views.extra_runs_2016),
    path('economy-2015/', views.economical_bowlers_2015),

    # Charts
    path('charts/matches-per-year/', views.matches_per_year_chart),
    path('charts/matches-won-per-team-year/', views.matches_won_per_team_year_chart),
    path('charts/extra-runs-2016/', views.extra_runs_2016_chart),
    path('charts/economy-2015/', views.economical_bowlers_2015_chart),
    path('charts/', views.charts_home),

]


