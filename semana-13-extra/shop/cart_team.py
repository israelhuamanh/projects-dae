"""Your cart. Complete every TODO until `python manage.py test` is green.

The rules (money, stock, coupons, checkout) are in README.md and in shop/domain.py. Do not change
shop/domain.py or the tests. Money is Decimal (never float) and the price always comes from the
catalog, never from the request.
"""
from decimal import Decimal

from shop.domain import (
    COUPONS,
    IGV_RATE,
    CartError,
    InvalidCoupon,
    InvalidQuantity,
    Line,
    OutOfStock,
    UnknownProduct,
    fmt,
    money,
)


def _check_qty(qty):
    """Validate that qty is a strictly positive integer (excluding booleans)."""
    if isinstance(qty, bool) or not isinstance(qty, int) or qty < 1:
        raise InvalidQuantity(f"Invalid quantity: {qty!r}")


class Cart:
    def __init__(self, catalog):
        self._catalog = catalog  # sku -> Product (price Decimal, stock int)
        self._qty = {}  # sku -> quantity, in insertion order
        self._coupon = None  # one coupon per cart

    # --- persistence between requests (already done) ---
    def to_state(self):
        return {"qty": dict(self._qty), "coupon": self._coupon}

    @classmethod
    def from_state(cls, catalog, state):
        cart = cls(catalog)
        cart._qty = {sku: int(q) for sku, q in state.get("qty", {}).items() if sku in catalog}
        cart._coupon = state.get("coupon")
        return cart

    # --- lines ---
    def add(self, sku, qty=1):
        """Add qty units of sku after validating qty, product existence, and total stock."""
        _check_qty(qty)
        product = self._catalog.get(sku)
        if product is None:
            raise UnknownProduct(f"Unknown product: {sku!r}")
        new_qty = self._qty.get(sku, 0) + qty
        if new_qty > product.stock:
            raise OutOfStock(
                f"{sku}: requested total {new_qty}, available stock {product.stock}"
            )
        self._qty[sku] = new_qty

    def remove(self, sku, qty=None):
        """Remove a full line (qty=None) or subtract qty, deleting the line if it reaches <= 0."""
        if sku not in self._qty:
            raise UnknownProduct(f"Product {sku!r} is not in the cart")
        if qty is None:
            del self._qty[sku]
            return
        _check_qty(qty)
        remaining = self._qty[sku] - qty
        if remaining <= 0:
            del self._qty[sku]
        else:
            self._qty[sku] = remaining

    def qty_of(self, sku):
        return self._qty.get(sku, 0)

    def lines(self):
        """Return Line objects in insertion order with unit prices read directly from the catalog."""
        return [
            Line(sku, self._catalog[sku].name, self._catalog[sku].price, qty)
            for sku, qty in self._qty.items()
        ]

    # --- coupon and totals ---
    def apply_coupon(self, code):
        """Apply a single normalized coupon code, replacing any previously applied coupon."""
        if not isinstance(code, str):
            raise InvalidCoupon(f"Invalid coupon code: {code!r}")
        normalized = code.strip().upper()
        if normalized not in COUPONS:
            raise InvalidCoupon(f"Unknown coupon: {normalized!r}")
        self._coupon = normalized

    def subtotal(self):
        """Return sum of unit_price * qty rounded half-up to cents as Decimal."""
        raw = sum((line.total for line in self.lines()), Decimal("0"))
        return money(raw)

    def discount(self):
        """Return coupon discount as Decimal (percent rounded half-up, fixed capped at subtotal)."""
        if not self._coupon:
            return Decimal("0.00")
        current_subtotal = self.subtotal()
        kind, amount = COUPONS[self._coupon]
        if kind == "percent":
            return money(current_subtotal * amount / Decimal("100"))
        return money(min(amount, current_subtotal))

    def igv(self):
        """Return 18% IGV on (subtotal - discount) rounded half-up to cents as Decimal."""
        base = self.subtotal() - self.discount()
        return money(base * IGV_RATE)

    def total(self):
        """Return (subtotal - discount) + igv as Decimal."""
        base = self.subtotal() - self.discount()
        return money(base) + self.igv()

    def summary(self):
        """Return API-ready dictionary with formatted two-decimal string amounts."""
        return {
            "lines": [
                {
                    "sku": line.sku,
                    "name": line.name,
                    "unit_price": fmt(line.unit_price),
                    "qty": line.qty,
                    "line_total": fmt(money(line.total)),
                }
                for line in self.lines()
            ],
            "coupon": self._coupon,
            "subtotal": fmt(self.subtotal()),
            "discount": fmt(self.discount()),
            "igv": fmt(self.igv()),
            "total": fmt(self.total()),
        }

    # --- checkout ---
    def checkout(self):
        """Validate non-empty cart and re-verify stock for all lines atomically before deducting."""
        if not self._qty:
            raise CartError("Cannot checkout an empty cart")
        for sku, qty in self._qty.items():
            product = self._catalog.get(sku)
            if product is None:
                raise UnknownProduct(f"Unknown product: {sku!r}")
            if qty > product.stock:
                raise OutOfStock(
                    f"{sku}: requested {qty}, available stock {product.stock}"
                )
        order = self.summary()
        for sku, qty in self._qty.items():
            self._catalog[sku].stock -= qty
        self._qty = {}
        self._coupon = None
        return order


def add_from_payload(cart, payload):
    """Validate untrusted JSON payload and add to cart; never reads client-supplied price."""
    if not isinstance(payload, dict) or not isinstance(payload.get("sku"), str):
        raise CartError("Payload must be a JSON object with a string 'sku'")
    cart.add(payload["sku"], payload.get("qty", 1))
