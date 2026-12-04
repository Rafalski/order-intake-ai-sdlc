"""Normalize orders and separate record validation failures from accepted work."""


class InvalidOrder(ValueError):
    """A record cannot be handed to fulfilment without correction."""


def normalize_order(record: dict) -> dict:
    """Return the fulfilment fields without retaining unrelated source metadata."""
    order_id = record.get("order_id")
    sku = record.get("sku")
    quantity = record.get("quantity")
    if not isinstance(order_id, str) or not order_id.strip():
        raise InvalidOrder("order_id_required")
    if not isinstance(sku, str) or not sku.strip():
        raise InvalidOrder("sku_required")
    if type(quantity) is not int or quantity <= 0:
        raise InvalidOrder("quantity_must_be_positive_integer")
    country_value = record.get("shipping_country")
    if country_value is None:
        raise InvalidOrder("shipping_country_required")
    if not isinstance(country_value, str):
        raise InvalidOrder("shipping_country_invalid")
    country = country_value.strip().upper()
    if not country:
        raise InvalidOrder("shipping_country_required")
    if len(country) != 2 or not country.isascii() or not country.isalpha():
        raise InvalidOrder("shipping_country_invalid")
    return {
        "order_id": order_id.strip(),
        "sku": sku.strip(),
        "quantity": quantity,
        "shipping_country": country,
    }


def process_batch(records: list[dict]) -> dict:
    """Preserve input order and record each validation rejection independently."""
    accepted, rejected = [], []
    for record in records:
        if not isinstance(record, dict):
            rejected.append({"order_id": None, "reason": "order_must_be_object"})
            continue
        try:
            accepted.append(normalize_order(record))
        except InvalidOrder as error:
            rejected.append({"order_id": record.get("order_id"), "reason": str(error)})
    return {
        "accepted": accepted,
        "rejected": rejected,
        "summary": {
            "received": len(records),
            "accepted": len(accepted),
            "rejected": len(rejected),
        },
    }
