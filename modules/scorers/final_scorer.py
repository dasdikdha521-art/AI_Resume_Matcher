from modules.scorers.skill_scorer import SkillScorer
from modules.scorers.experience_scorer import ExperienceScorer
from modules.scorers.location_scorer import LocationScorer
from modules.scorers.behavior_scorer import BehaviorScorer
from modules.scorers.career_scorer import CareerScorer


class FinalScorer:

    def __init__(self):

        self.skill = SkillScorer()
        self.experience = ExperienceScorer()
        self.location = LocationScorer()
        self.behavior = BehaviorScorer()
        self.career = CareerScorer()


    def score(self, candidate):

        skill_score = self.skill.score(candidate)

        experience_score = self.experience.score(candidate)

        location_score = self.location.score(candidate)

        behavior_score = self.behavior.score(candidate)

        career_score = self.career.score(candidate)

        final_score = (
             skill_score +
             experience_score +
             location_score +
             behavior_score +
             career_score
        )

        # deterministic tie breaker
        signals = candidate.get("redrob_signals", {})

        activity_bonus = signals.get(
             "profile_views_received_30d",
             0
             ) / 100

        final_score += activity_bonus




        return final_score