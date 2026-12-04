def subtotal_cents(unit_cents, quantity):
    return unit_cents * quantity

def discounted_cents(unit_cents, quantity, percent):
    subtotal = subtotal_cents(unit_cents, quantity)
    return subtotal - unit_cents * percent // 100
