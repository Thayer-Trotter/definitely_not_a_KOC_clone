class Army():
    def __init__(self):
        self.size = 40
        self.untrained = 40
        self.attackers = 0
        self.defenders = 0
        self.sentries = 0
        self.spies = 0
        self.workers = 0

    def train_troops(self, current_player, training_type: str, num_to_train: int, current_gold) -> str:
        training_cost = num_to_train * 5

        if training_cost > current_gold:
            return "cannot afford to train this many"
        elif self.untrained < num_to_train:
            return "not enough untrained troops"
        else:
            current_player.decrease_gold(training_cost)
            if training_type == "attacker":
                train_attackers(num_to_train)
            elif training_type == "defenders":
                train_defenders(num_to_train)
            elif training_type == "sentries":
                train_sentries(num_to_train)
            elif training_type == "spies":
                train_spies(num_to_train)
            elif training_type == "workers":
                train_workers(num_to_train)

            return "trained successfully"

    def train_attackers(self, num_to_train: int):
        self.untrained -= num_to_train
        self.attackers += num_to_train

    def train_defenders(self, num_to_train: int):
        self.untrained -= num_to_train
        self.defenders += num_to_train

    def train_sentries(self, num_to_train: int):
        self.untrained -= num_to_train
        self.sentries += num_to_train
    
    def train_spies(self, num_to_train: int):
        self.untrained -= num_to_train
        self.spies += num_to_train

    def train_workers(self, num_to_train: int):
        self.untrained -= num_to_train
        self.workers += num_to_train
