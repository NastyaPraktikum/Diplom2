scooter_rent=# select c.login, count(o.id) from "Couriers" as c inner join "Orders" as o on c.id = o."courierId" where "inDelivery" = true group by c.login;
 login  | count
--------+-------
 erli   |     2
 goblin |     2
 test   |     2
(3 rows)

scooter_rent=# select track, case when finished = true then 2 when cancelled = true then -1 when "inDelivery" = true then 1 else 0 end from "Orders";
 track  | case
--------+------
 366937 |    0
 556221 |    1
 556221 |    1
 256781 |    1
 256781 |    2
 999952 |   -1
(6 rows)