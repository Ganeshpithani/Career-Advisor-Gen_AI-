class ChatMemory:

    def __init__(self):
        self.chat_history = []

    def add_user_message(self, message):
        self.chat_history.append({
            "role": "user",
            "content": message
        })

    def add_bot_message(self, message):
        self.chat_history.append({
            "role": "bot",
            "content": message
        })

    def get_history(self):
        return self.chat_history