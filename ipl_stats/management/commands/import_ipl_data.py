import csv
from django.core.management.base import BaseCommand
from django.db import transaction
from ipl_stats.models import Team, Match, Delivery


class Command(BaseCommand):
    help = "Import IPL matches and deliveries data"

    def handle(self, *args, **kwargs):
        self.stdout.write("Starting IPL data import...")

        with transaction.atomic():
            self.import_matches()
            self.import_deliveries()

        self.stdout.write(self.style.SUCCESS("IPL data imported successfully"))

    def import_matches(self):
        with open('data/matches.csv', newline='') as file:
            reader = csv.DictReader(file)

            for row in reader:
                team1, _ = Team.objects.get_or_create(name=row['team1'])
                team2, _ = Team.objects.get_or_create(name=row['team2'])

                winner = None
                if row['winner']:
                    winner, _ = Team.objects.get_or_create(name=row['winner'])

                Match.objects.create(
                    id=row['id'],
                    season=row['season'],
                    team1=team1,
                    team2=team2,
                    winner=winner
                )

    def import_deliveries(self):
        with open('data/deliveries.csv', newline='') as file:
            reader = csv.DictReader(file)

            for row in reader:
                match = Match.objects.get(id=row['match_id'])

                batting_team, _ = Team.objects.get_or_create(
                    name=row['batting_team']
                )
                bowling_team, _ = Team.objects.get_or_create(
                    name=row['bowling_team']
                )

                Delivery.objects.create(
                    match=match,
                    batting_team=batting_team,
                    bowling_team=bowling_team,
                    bowler=row['bowler'],
                    extra_runs=row['extra_runs'],
                    total_runs=row['total_runs']
                )
