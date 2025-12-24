from django.shortcuts import render
from django.http import JsonResponse
from django.db.models import Count, Sum
from .models import Match, Delivery


def matches_per_year(request):
    data = (
        Match.objects
        .values('season')
        .annotate(total_matches=Count('id'))
        .order_by('season')
    )
    return JsonResponse(list(data), safe=False)

def matches_per_year_chart(request):
    return render(request, 'ipl_stats/matches_per_year.html')

def matches_won_per_team_year(request):
    data = (
        Match.objects
        .values('season', 'winner__name')
        .annotate(wins=Count('id'))
        .order_by('season')
    )
    return JsonResponse(list(data), safe=False)

def matches_won_per_team_year_chart(request):
    return render(request, 'ipl_stats/matches_won_per_team_year.html')

def extra_runs_2016(request):
    data = (
        Delivery.objects
        .filter(match__season=2016)
        .values('bowling_team__name')
        .annotate(extra_runs=Sum('extra_runs'))
        .order_by('-extra_runs')
    )
    return JsonResponse(list(data), safe=False)

def extra_runs_2016_chart(request):
    return render(request, 'ipl_stats/extra_runs_2016.html')

def economical_bowlers_2015(request):
    deliveries = (
        Delivery.objects
        .filter(match__season=2015)
        .values('bowler')
        .annotate(
            runs=Sum('total_runs'),
            balls=Count('id')
        )
    )

    result = []
    for d in deliveries:
        overs = d['balls'] / 6
        if overs > 0:
            economy = d['runs'] / overs
            result.append({
                'bowler': d['bowler'],
                'economy': round(economy, 2)
            })

    result = sorted(result, key=lambda x: x['economy'])[:10]
    return JsonResponse(result, safe=False)


def economical_bowlers_2015_chart(request):
    return render(request, 'ipl_stats/economical_bowlers_2015.html')

def charts_home(request):
    return render(request, 'ipl_stats/charts_home.html')
