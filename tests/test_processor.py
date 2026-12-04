"""Order normalization and batch reconciliation checks."""

import unittest

from order_intake.processor import process_batch


def order(**overrides):
    return {
        "order_id": "ORD-1042",
        "sku": "DESK-LAMP-01",
        "quantity": 2,
        "shipping_country": "GB",
        **overrides,
    }


class ProcessorTests(unittest.TestCase):
    def test_accepts_valid_order(self):
        result = process_batch([order()])
        self.assertEqual(result["accepted"], [order()])
        self.assertEqual(result["rejected"], [])
        self.assertEqual(
            result["summary"], {"received": 1, "accepted": 1, "rejected": 0}
        )

    def test_normalizes_country_and_identifiers(self):
        result = process_batch([order(order_id=" ORD-1042 ", shipping_country=" gb ")])
        self.assertEqual(result["accepted"], [order()])

    def test_empty_batch(self):
        self.assertEqual(
            process_batch([]),
            {
                "accepted": [],
                "rejected": [],
                "summary": {"received": 0, "accepted": 0, "rejected": 0},
            },
        )

    def test_invalid_quantity_does_not_block_valid_order(self):
        result = process_batch([order(quantity=0), order(order_id="ORD-1043")])
        self.assertEqual(result["accepted"], [order(order_id="ORD-1043")])
        self.assertEqual(
            result["rejected"],
            [{"order_id": "ORD-1042", "reason": "quantity_must_be_positive_integer"}],
        )

    def test_rejects_boolean_and_fractional_quantities(self):
        for quantity in (True, 1.5, "2", -1):
            with self.subTest(quantity=quantity):
                result = process_batch([order(quantity=quantity)])
                self.assertEqual(result["summary"]["rejected"], 1)

    def test_rejects_invalid_country_format(self):
        result = process_batch([order(shipping_country="GBR")])
        self.assertEqual(result["rejected"][0]["reason"], "shipping_country_invalid")

    def test_null_shipping_country_rejects_only_that_record(self):
        result = process_batch(
            [
                order(order_id="ORD-1045", shipping_country=None),
                order(order_id="ORD-1046", sku="MONITOR-ARM-02"),
            ]
        )
        self.assertEqual(
            result["accepted"],
            [order(order_id="ORD-1046", sku="MONITOR-ARM-02")],
        )
        self.assertEqual(
            result["rejected"],
            [{"order_id": "ORD-1045", "reason": "shipping_country_required"}],
        )
        self.assertEqual(
            result["summary"], {"received": 2, "accepted": 1, "rejected": 1}
        )

    def test_rejects_missing_order_identifier_and_sku(self):
        for fields in ({"order_id": ""}, {"sku": None}):
            with self.subTest(fields=fields):
                result = process_batch([order(**fields)])
                self.assertEqual(result["summary"]["rejected"], 1)

    def test_discards_unrelated_metadata(self):
        self.assertEqual(
            process_batch([order(source="partner")])["accepted"], [order()]
        )

    def test_preserves_accepted_order(self):
        records = [order(order_id="ORD-1043"), order(order_id="ORD-1042")]
        self.assertEqual(process_batch(records)["accepted"], records)

    def test_non_object_record_is_rejected(self):
        result = process_batch([None, order()])
        self.assertEqual(result["accepted"], [order()])
        self.assertEqual(result["rejected"][0]["reason"], "order_must_be_object")


if __name__ == "__main__":
    unittest.main()
