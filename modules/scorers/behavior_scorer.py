class BehaviorScorer:

    def score(self, candidate):

        score = 0

        signals = candidate.get("redrob_signals", {})


        # Profile completeness
        completeness = signals.get(
            "profile_completeness_score",
            0
        )

        if completeness >= 80:
            score += 3
        elif completeness >= 50:
            score += 2


        # Active candidate
        if signals.get("open_to_work_flag") is True:
            score += 3


        # Recruiter response
        response_rate = signals.get(
            "recruiter_response_rate",
            0
        )

        if response_rate >= 0.5:
            score += 3
        elif response_rate >= 0.25:
            score += 2


        # Interview completion
        interview = signals.get(
            "interview_completion_rate",
            0
        )

        if interview >= 0.7:
            score += 2


        # Offer acceptance
        acceptance = signals.get(
            "offer_acceptance_rate",
            0
        )

        if acceptance >= 0.5:
            score += 2


        # Recent activity
        if signals.get("last_active_date"):
            score += 2


        # Cap at 15
        if score > 15:
            score = 15


        return score