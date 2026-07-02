class ValidationAgent:
    def validate(self, response):
        if response is None:
            return False

        if not isinstance(response, str):
            return False

        if len(response.strip()) == 0:
            return False

        return True