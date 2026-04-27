class EntregarPicking:
    def __init__(self, doc_entry):
        self.doc_entry = doc_entry

    def to_dict(self):
        return {
            "DocEntry": self.doc_entry
        }
