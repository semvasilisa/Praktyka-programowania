class TennisGame2:
    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.p1points = 0
        self.p2points = 0

    def won_point(self, player_name):
        if player_name == self.player1_name:
            self.p1_score()
        else:
            self.p2_score()
    
    SCORE_NAMES = ["Love", "Fifteen", "Thirty", "Forty"]

    def is_draw(self):
        return self.p1points == self.p2points

    def get_draw_score(self):
        if self.p1points < 3:
            return f"{self.SCORE_NAMES[self.p1points]}-All"
        return "Deuce"

    def is_endgame(self):
        return self.p1points >= 4 or self.p2points >= 4

    def get_endgame_score(self):
        difference = self.p1points - self.p2points
        if difference == 1:
            return f"Advantage {self.player1_name}"
        elif difference == -1:
            return f"Advantage {self.player2_name}"
        elif difference >= 2:
            return f"Win for {self.player1_name}"
        else:
            return f"Win for {self.player2_name}"
        
    def get_normal_score(self):
            return f"{self.SCORE_NAMES[self.p1points]}-{self.SCORE_NAMES[self.p2points]}"

    def score(self):
            if self.is_draw():
                return self.get_draw_score()
            elif self.is_endgame():
                return self.get_endgame_score()
            else:
                return self.get_normal_score()

    # def set_p1_score(self, number):
    #     for i in range(number):
    #         self.p1_score()

    # def set_p2_score(self, number):
    #     for i in range(number):
    #         self.p2_score()

    def p1_score(self):
        self.p1points += 1

    def p2_score(self):
        self.p2points += 1
