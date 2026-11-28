class TennisGame:
    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.player1_points = 0
        self.player2_points = 0

    def won_point(self, player_name):
        if player_name == "player1":
            self.player1_points = self.player1_points + 1
        else:
            self.player2_points = self.player2_points + 1

    def _tie_score(self):
        if self.player1_points == 0:
            return "Love-All"
        elif self.player1_points == 1:
            return "Fifteen-All"
        elif self.player1_points == 2:
            return "Thirty-All"
        else:
            return "Deuce"

    def _advantage_or_win_score(self):
        point_difference = self.player1_points - self.player2_points

        if point_difference == 1:
            return "Advantage player1"
        elif point_difference == -1:
            return "Advantage player2"
        elif point_difference >= 2:
            return "Win for player1"
        else:
            return "Win for player2"

    def get_score(self):
        score = ""
        temp_score = 0

        if self.player1_points == self.player2_points:
            score = self._tie_score()
        elif self.player1_points >= 4 or self.player2_points >= 4:
            score = self._advantage_or_win_score()
        else:
            for i in range(1, 3):
                if i == 1:
                    temp_score = self.player1_points
                else:
                    score = score + "-"
                    temp_score = self.player2_points

                if temp_score == 0:
                    score = score + "Love"
                elif temp_score == 1:
                    score = score + "Fifteen"
                elif temp_score == 2:
                    score = score + "Thirty"
                elif temp_score == 3:
                    score = score + "Forty"

        return score
