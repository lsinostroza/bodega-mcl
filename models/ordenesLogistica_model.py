class OrdenesLogistica:
#T0."DocEntry" , T0."DocNum", TO_VARCHAR (TO_DATE(T0."DocDate"), 'DD-MM-YYYY') as "DocDate", T0."CardCode"
#, T0."CardName", cast(T0."NumAtCard" as varchar) as "NumAtCard", T1."PickIdNo", T9."ItmsGrpNam" as "TipoProducto" 

    def __init__(self, DocEntry, DocNum, DocDate, CardCode, CardName, NumAtCard, PickIdNo, TipoProducto):
        self.DocEntry = DocEntry
        self.DocNum = DocNum
        self.DocDate = DocDate
        self.CardCode = CardCode
        self.CardName = CardName
        self.NumAtCard = NumAtCard
        self.PickIdNo = PickIdNo 
        self.TipoProducto = TipoProducto

    def to_dict(self):
        return {

            "DocEntry": self.DocEntry,
            "OrdenVenta": self.DocNum,
            "Fecha": self.DocDate,
            "CardCode": self.CardCode,
            "CardName": self.CardName,
            "OrdenCompra": self.NumAtCard,
            "Picking": self.PickIdNo,
            "TipoProducto": self.TipoProducto


        }
        