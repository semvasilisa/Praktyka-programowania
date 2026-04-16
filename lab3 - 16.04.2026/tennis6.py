class TennisGame6:
    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.player1_score = 0
        self.player2_score = 0

    def won_point(self, player_name):
        if player_name == self.player1_name:
            self.player1_score += 1
        else:
            self.player2_score += 1

    SCORE_NAMES = ["Love", "Fifteen", "Thirty", "Forty"]

    def score(self):
        # result: str

        # draw
        if self.player1_score == self.player2_score:
            if self.player1_score < 3:
                return f"{self.SCORE_NAMES[self.player1_score]}-All"
            return "Deuce"
    

        # end game
        if self.player1_score >= 4 or self.player2_score >= 4:
            # end-game score
            # insted of repeating self.player1_score - self.player2_score we use one variable 
            difference = self.player1_score - self.player2_score

            if difference == 1:
                return f"Advantage {self.player1_name}"
            elif difference == -1:
               return f"Advantage {self.player2_name}"
            elif difference >= 2:
                return f"Win for {self.player1_name}"
            else:
                return f"Win for {self.player2_name}"

        # regular score
        return f"{self.SCORE_NAMES[self.player1_score]}-{self.SCORE_NAMES[self.player2_score]}"
        