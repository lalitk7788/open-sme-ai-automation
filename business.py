from decimal import Decimal, ROUND_HALF_UP

def money(value):
    return Decimal(str(value)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)

def quotation(quantity: int, unit_price: float, discount_percent: float = 0, gst_percent: float = 18) -> dict:
    if quantity <= 0 or unit_price < 0 or not 0 <= discount_percent <= 100 or not 0 <= gst_percent <= 100:
        raise ValueError('Invalid quotation inputs')
    subtotal = money(Decimal(str(unit_price))*quantity)
    discount = money(subtotal*Decimal(str(discount_percent))/100)
    taxable = subtotal-discount
    tax = money(taxable*Decimal(str(gst_percent))/100)
    return {k:str(v) for k,v in dict(subtotal=subtotal,discount=discount,taxable=taxable,gst=tax,total=taxable+tax).items()}

def manufacturing_cost(material: float, labour: float, overhead: float, units: int = 1) -> dict:
    if min(material,labour,overhead)<0 or units<=0: raise ValueError('Invalid costs or units')
    total=sum(Decimal(str(x)) for x in (material,labour,overhead))
    return {'total':str(money(total)), 'per_unit':str(money(total/units))}

def low_stock(items: list[dict]) -> list[dict]:
    return [item for item in items if float(item['stock']) <= float(item['reorder_level'])]
