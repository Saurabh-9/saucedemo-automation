import json
import os

class ConfigReader:
    def __init__(self, config_file='config/config.json'):
        self.config_file = config_file
        with open(self.config_file, 'r') as f:
            self.config = json.load(f)

    def get_base_url(self):
        return self.config['base_url']

    def get_timeout(self):
        return self.config['timeout']

    def get_credentials(self, user_type):
        return self.config['credentials'].get(user_type, {})

    def get_checkout_data(self):
        return self.config['checkout_data']