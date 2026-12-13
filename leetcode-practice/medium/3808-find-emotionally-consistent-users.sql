-- LeetCode 3808. Find Emotionally Consistent Users — Medium
-- https://leetcode.com/problems/find-emotionally-consistent-users/
-- Submission 2211225662 — Accepted, MySQL

-- My thinking:
-- I count each user's reactions by type and total them up per user. Since
-- each user can react to a given piece of content only once, the total number
-- of reactions equals the number of different content items. The dominant
-- reaction is the most frequent one, and its share of all the user's
-- reactions is the reaction ratio. I keep users who reacted to at least five
-- different pieces of content and whose dominant reaction makes up at least
-- 60% of their reactions, comparing the unrounded ratio and rounding only
-- for display. I order by the ratio descending, then by user id.
WITH counts AS (
    SELECT
        user_id,
        reaction,
        COUNT(*) AS cnt,
        SUM(COUNT(*)) OVER (PARTITION BY user_id) AS total_reactions
    FROM reactions
    GROUP BY user_id, reaction
),
dominant AS (
    SELECT
        user_id,
        reaction AS dominant_reaction,
        cnt,
        total_reactions,
        ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY cnt DESC, reaction ASC) AS rn
    FROM counts
)
SELECT
    user_id,
    dominant_reaction,
    ROUND(cnt / total_reactions, 2) AS reaction_ratio
FROM dominant
WHERE rn = 1
  AND total_reactions >= 5
  AND cnt / total_reactions >= 0.6
ORDER BY reaction_ratio DESC, user_id ASC;
