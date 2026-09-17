create table pick_lines (
  order_number  bigint not null,
  warehouse     text not null,
  sku           text not null,
  qty           integer not null check (qty > 0),
  bin           text not null,
  picked_at     timestamptz
);

create index pick_lines_open_idx on pick_lines (warehouse) where picked_at is null;
