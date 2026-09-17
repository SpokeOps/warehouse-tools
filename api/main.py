"""Warehouse API: pick lists, receiving and cycle counts."""
import os

import psycopg
from azure.identity import DefaultAzureCredential
from fastapi import FastAPI, HTTPException

app = FastAPI(title="Halbreck Warehouse", version="3.4.0")
identity = DefaultAzureCredential()
POSTGRES_SCOPE = "https://ossrdbms-aad.database.windows.net/.default"


def database():
    return psycopg.connect(
        os.environ["DATABASE_URL"],
        user=os.environ["DATABASE_AAD_USER"],
        password=identity.get_token(POSTGRES_SCOPE).token,
    )


@app.get("/")
def root():
    return {"service": "warehouse", "version": app.version}


@app.get("/picklists/{warehouse}")
def pick_list(warehouse: str):
    with database() as db:
        rows = db.execute(
            "select order_number, sku, qty, bin from pick_lines where warehouse = %s and picked_at is null"
            " order by order_number, bin",
            (warehouse,),
        ).fetchall()
    return [{"order": r[0], "sku": r[1], "qty": r[2], "bin": r[3]} for r in rows]


@app.post("/receiving/{po}")
def receive(po: str, lines: list[dict]):
    with database() as db:
        if not db.execute("select 1 from purchase_orders where number = %s", (po,)).fetchone():
            raise HTTPException(404, "No purchase order has that number.")
        for line in lines:
            db.execute(
                "insert into received_lines (po, sku, qty) values (%s, %s, %s)", (po, line["sku"], line["qty"])
            )
    return {"po": po, "lines": len(lines)}
