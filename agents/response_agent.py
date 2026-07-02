class ResponseAgent:
    def format_response(self, response):

        return {
            "status": "success",
            "answer": response
        }

    def error(self, message):
        return {
            "status": "error",
            "answer": message
        }