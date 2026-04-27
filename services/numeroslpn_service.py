from config.connSQL import get_connectionSQL
from models.numeroslpn_model import NumerosLPN

# (Este es tu método actual que trae la Entrega)

def get_numeroslpn(docnum):
    try:
        conn = get_connectionSQL()
        cursor = conn.cursor()

        query = """ Select L.OrdenVenta, L.CardCode, L.CardName
            , '' as 'Cita', L.NumAtCard as 'OrdeCompra', '' as 'Bodega', L.TipoProducto, L.ItemCode, L.SKU, L.Local, L.Tienda, L.CantidadFinal
            , case when len(L.numlpn)=6 and L.CardCode='C96792430-XD' then '307724843000' + cast(L.numlpn as varchar) 
            when len(L.numlpn)=7 and L.CardCode='C96792430-XD' then '30772484300' + cast(L.numlpn as varchar)
            when len(L.numlpn)=8 and L.CardCode='C96792430-XD' then '3077248430' + cast(L.numlpn as varchar)	
            when len(L.numlpn)=6 and L.CardCode='C76821330-XD' or L.CardCode='C76821330-CDIS' or L.CardCode='C76821330-5' then '772484300000' + cast(L.numlpn as varchar)
            when len(L.numlpn)=7 and L.CardCode='C76821330-XD' or L.CardCode='C76821330-CDIS' or L.CardCode='C76821330-5' then '77248430000' + cast(L.numlpn as varchar)
            when len(L.numlpn)=8 and L.CardCode='C76821330-XD' or L.CardCode='C76821330-CDIS' or L.CardCode='C76821330-5' then '7724843000' + cast(L.numlpn as varchar)
            else '' end 'NumLPN', '' as 'Guia', L.Embalaje
			, case when isnull(L.EAN13,'')='' then '' 
			    when L.CardCode='C76821330-XD' then I.EANMAKITA
				when l.CardCode='C96792430-XD' then l.ean13 
				else '' end 'EAN13' 
            from SAP.dbo.LPNCrossDocking L
			left join SAP.dbo.CodigosImperial I on i.ItemCode=L.ItemCode
			where L.OrdenVenta = ?  
			order by L.NumLPN  """
                
        cursor.execute(query, (docnum))
        rows = cursor.fetchall()

        numeroslpn = []
        for row in rows:
            numlpn = NumerosLPN(*row)
            numeroslpn.append(numlpn.to_dict())


        if not numeroslpn:
            return None
        else:
            return numeroslpn


    except Exception as e:
        raise Exception(f"Error al obtener la Entrega: {str(e)}")
    

    finally:
        try:
            if cursor: cursor.close()
        finally:
            if conn: conn.close()



