class SriFilters:
    @staticmethod
    def text(message):
        return message.text is not None

sri_filters = SriFilters()
