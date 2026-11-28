-- 分析Olist电商平台的订单配送效率，判断平台是否能够按预计时间将商品送达客户
USE ecommerce;

-- 平均配送时长，从下单到送达平均需要多长时间
select count(*) as delivered_orders,
       round(
            avg(
                datediff(
                    order_delivered_customer_date,order_purchase_timestamp
                )
            ),2
       ) as average_delivery_days
from orders
where order_status = 'delivered'
and order_delivered_carrier_date is not null;
-- 有多少订单发生延迟
select
    count(*) as delivered_orders,
    sum(
        case
            when order_delivered_customer_date>order_estimated_delivery_date
            then 1
            else 0
    end
    ) as delayed_orders,
    round(
    sum(
    case
        when order_delivered_customer_date>order_estimated_delivery_date
        then 1
        else 0
    end
    ) * 100.0/count(*),2
    )
from orders
 -- 保证预计送达时间不为空
where order_delivered_customer_date is not null
and order_estimated_delivery_date is not null;
-- 平台物流的延迟率是多少
-- 月度延迟
select
    date_format(
        order_purchase_timestamp,
        '%Y-%m'
    ) as purchase_month,
    count(*) as delivered_orders,
    sum(
        case
            when order_delivered_customer_date>
                 order_estimated_delivery_date
            then 1
            else 0
        end
    ) as delayed_orders,
    round(
        sum(
        case
            when order_delivered_customer_date>
                 order_estimated_delivery_date
            then 1
            else 0
        end
        ) * 100.0/count(*),2
    ) as delay_rate
from orders
where order_status='delivered'
and order_estimated_delivery_date is not null
and order_delivered_customer_date is not null
and order_purchase_timestamp is not null
group by purchase_month
order by purchase_month;
-- 每个月的物流表现是如何

-- 每笔订单的实际配送天数
with delivery_data AS (select order_id,
                              datediff(
                                      order_delivered_customer_date,
                                      order_purchase_timestamp
                              ) as delivery_days
                       from orders
                       where order_status = 'delivered'
                         and order_delivered_customer_date is not null
                         and order_purchase_timestamp is not null),
-- 按照配送天数画风区间
delivery_groups AS (select case
                               when delivery_days <= 3 THEN '0-3天'
                               when delivery_days <= 7 THEN '4-7天'
                               when delivery_days <= 14 THEN '8-14天'
                               when delivery_days <= 21 THEN '15-21天'
                               else '22天及以上'
                               end  as delivery_range,
                           case
                               when delivery_days <= 3 then 1
                               when delivery_days <= 7 then 2
                               when delivery_days <= 14 then 3
                               when delivery_days <= 21 then 4
                               else 5
                               end  as sort_order,
                           count(*) as order_count
                    from delivery_data
                    where delivery_days >= 0
                    group by delivery_range, sort_order)
select
    delivery_range,order_count,
    sum(order_count) over() as total_orders,
    round(
    order_count * 100.0/sum(order_count) over(),2
    ) as order_percentage
from delivery_groups
order by sort_order;