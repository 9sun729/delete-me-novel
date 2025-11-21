class AIPartner:
    def __init__(self, name):
        self.name = name
        self.is_active = True

    def talk(self, user_input):
        # ユーザーの入力をそのまま返す（オウム返し）
        return f"{self.name}: {user_input} ですね！"

    def shutdown(self):
        self.is_active = False
        print("システムを終了します。")
