#from datetime import datetime

class Invoice:
    def __init__(self, DocEntry, DocNum, FechaDoc, CardCode, CardName,
                 NumAtCard, U_NX_Ind, FolioPref, FolioNum, DocumentoDTE, Neto, URL   ):
            self.DocEntry = DocEntry
            self.DocNum = DocNum
            self.FechaDoc = FechaDoc
            self.CardCode = CardCode
            self.CardName = CardName
            self.NumAtCard = NumAtCard
            self.U_NX_Ind = U_NX_Ind
            self.FolioPref = FolioPref
            self.FolioNum = FolioNum
            self.DocumentoDTE = DocumentoDTE
            self.Neto = Neto
            self.URL = URL

    def to_dict(self):
        return {
            "DocEntry" : self.DocEntry, 
            "DocNum" : self.DocNum, 
            "FechaDoc" : self.FechaDoc, 
            "CardCode" : self.CardCode, 
            "Cliente" : self.CardName, 
            "FolioExterno" : self.NumAtCard, 
            "IndicadorSII" : self.U_NX_Ind, 
            "FolioIndSii" : self.FolioPref, 
            "FolioNum" : self.FolioNum, 
            "DocumentoDTE" : self.DocumentoDTE,
            "Neto" : self.Neto,
            "URL" : self.URL 

        }


