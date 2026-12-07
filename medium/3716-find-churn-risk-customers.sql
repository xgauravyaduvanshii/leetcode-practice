-- LeetCode 3716. Find Churn Risk Customers — Medium
-- https://leetcode.com/problems/find-churn-risk-customers/
-- Submission 2211224163 — Accepted, MySQL

-- My thinking:
-- I find each user's most recent event (breaking same-day ties by the highest
-- event id) to get their current plan and amount, and I also compute their
-- highest historical monthly amount, their total days as a subscriber, and
-- whether they ever downgraded. A user is at churn risk when their latest
-- event is not a cancellation, they downgraded at least once, their current
-- amount is under half of their historical maximum, and they have been
-- subscribed for at least 60 days. I order by days as a subscriber
-- descending, then by user id.
WITH last_event AS (
    SELECT
        user_id,
        event_type,
        plan_name,
        monthly_amount,
        ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY event_date DESC, event_id DESC) AS rn
    FROM subscription_events
),
agg AS (
    SELECT
        user_id,
        MAX(monthly_amount) AS max_historical_amount,
        DATEDIFF(MAX(event_date), MIN(event_date)) AS days_as_subscriber,
        SUM(event_type = 'downgrade') AS downgrade_count
    FROM subscription_events
    GROUP BY user_id
)
SELECT
    l.user_id,
    l.plan_name AS current_plan,
    l.monthly_amount AS current_monthly_amount,
    a.max_historical_amount,
    a.days_as_subscriber
FROM last_event l
JOIN agg a ON a.user_id = l.user_id
WHERE l.rn = 1
  AND l.event_type <> 'cancel'
  AND a.downgrade_count >= 1
  AND l.monthly_amount < 0.5 * a.max_historical_amount
  AND a.days_as_subscriber >= 60
ORDER BY a.days_as_subscriber DESC, l.user_id ASC;
