\# TPC-H Schema Notes



\- region: 5 regions (AFRICA, AMERICA, ASIA, EUROPE, MIDDLE EAST). Key: r\_regionkey.

\- nation: 25 countries, har ek ek region se linked. Key: n\_nationkey, n\_regionkey se region se join hota hai.

\- customer: customers ki list. Key: c\_custkey. c\_nationkey se nation se join hota hai.

\- orders: customer ke orders. Key: o\_orderkey. o\_custkey se customer se join hota hai. o\_totalprice order ki total value hai, o\_orderdate order ki date hai.

\- lineitem: order ke andar ke items. o\_orderkey se orders se join hota hai (l\_orderkey). l\_quantity, l\_extendedprice, l\_discount, l\_shipdate yahan hain. Revenue = l\_extendedprice \* (1 - l\_discount).

\- part: products ki list. Key: p\_partkey. p\_name, p\_brand, p\_type, p\_retailprice.

\- supplier: suppliers ki list. Key: s\_suppkey. s\_nationkey se nation se join hota hai.

\- partsupp: kaunsa supplier kaunsa part kitni price par deta hai. Keys: ps\_partkey, ps\_suppkey.



\## Important joins

\- orders.o\_custkey = customer.c\_custkey

\- customer.c\_nationkey = nation.n\_nationkey

\- nation.n\_regionkey = region.r\_regionkey

\- lineitem.l\_orderkey = orders.o\_orderkey

\- lineitem.l\_partkey = part.p\_partkey

\- lineitem.l\_suppkey = supplier.s\_suppkey

