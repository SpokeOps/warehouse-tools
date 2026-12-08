"""Shipping labels from the carrier's label service."""
import os

import httpx


def print_label(order_number: int, cartons: int) -> bytes:
    answer = httpx.post(
        os.environ["LABEL_SERVICE_URL"] + "/labels",
        headers={"Authorization": f"Bearer {os.environ['LABEL_SERVICE_TOKEN']}"},
        json={"reference": str(order_number), "cartons": cartons, "format": "zpl"},
        timeout=30,
    )
    answer.raise_for_status()
    return answer.content
