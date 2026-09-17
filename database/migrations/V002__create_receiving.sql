create table purchase_orders (
  number    text primary key,
  supplier  text not null,
  due_on    date not null
);

create table received_lines (
  po           text not null references purchase_orders (number),
  sku          text not null,
  qty          integer not null check (qty > 0),
  received_at  timestamptz not null default now()
);
