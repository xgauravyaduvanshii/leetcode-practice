-- LeetCode 3642. Find Books with Polarized Opinions — Medium
-- https://leetcode.com/problems/find-books-with-polarized-opinions/
-- Submission 2211221594 — Accepted, MySQL

-- My thinking:
-- I group the reading sessions by book and look at the range of ratings and
-- how many of them are extreme (2 or below, or 4 or above). A book is
-- polarized when it has at least one rating of 4 or more and at least one of
-- 2 or less, at least five sessions in total, and at least 60% of its
-- ratings are extreme. I order by the polarization score descending, then by
-- title descending.
SELECT
    b.book_id,
    b.title,
    b.author,
    b.genre,
    b.pages,
    MAX(rs.session_rating) - MIN(rs.session_rating) AS rating_spread,
    ROUND(SUM(CASE WHEN rs.session_rating <= 2 OR rs.session_rating >= 4 THEN 1 ELSE 0 END) / COUNT(*), 2) AS polarization_score
FROM books b
JOIN reading_sessions rs ON rs.book_id = b.book_id
GROUP BY b.book_id, b.title, b.author, b.genre, b.pages
HAVING COUNT(*) >= 5
   AND SUM(rs.session_rating >= 4) >= 1
   AND SUM(rs.session_rating <= 2) >= 1
   AND SUM(CASE WHEN rs.session_rating <= 2 OR rs.session_rating >= 4 THEN 1 ELSE 0 END) / COUNT(*) >= 0.6
ORDER BY polarization_score DESC, b.title DESC;
