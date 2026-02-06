from django.test import TestCase
from .models import User, Team, Activity, Workout, Leaderboard

class ModelTests(TestCase):
    def setUp(self):
        self.team = Team.objects.create(name='Marvel')
        self.user = User.objects.create(name='Iron Man', email='ironman@marvel.com', team=self.team)

    def test_user_creation(self):
        self.assertEqual(self.user.name, 'Iron Man')
        self.assertEqual(self.user.email, 'ironman@marvel.com')
        self.assertEqual(self.user.team.name, 'Marvel')

    def test_activity_creation(self):
        activity = Activity.objects.create(user=self.user, activity_type='Running', duration_minutes=30)
        self.assertEqual(activity.activity_type, 'Running')
        self.assertEqual(activity.duration_minutes, 30)
        self.assertEqual(activity.user, self.user)

    def test_workout_creation(self):
        workout = Workout.objects.create(user=self.user, description='Chest workout', duration=40)
        self.assertEqual(workout.description, 'Chest workout')
        self.assertEqual(workout.duration, 40)
        self.assertEqual(workout.user, self.user)

    def test_leaderboard_creation(self):
        leaderboard = Leaderboard.objects.create(user=self.user, points=100)
        self.assertEqual(leaderboard.points, 100)
        self.assertEqual(leaderboard.user, self.user)
