class ReceiptStorage:
    def __init__(self):
        self._store = {}

    def save(self, receipt_id, receipt):
        self._store[receipt_id] = receipt

    def get(self, receipt_id):
        return self._store.get(receipt_id)


storage = ReceiptStorage()