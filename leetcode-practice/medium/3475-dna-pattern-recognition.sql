-- LeetCode 3475. DNA Pattern Recognition — Medium
-- https://leetcode.com/problems/dna-pattern-recognition/
-- Submission 2211209402 — Accepted, MySQL

-- My thinking:
-- Each flag is a simple pattern check on the DNA string: it starts with ATG
-- for a start codon, ends with TAA, TAG or TGA for a stop codon, and contains
-- ATAT or GGG anywhere. LIKE with % wildcards gives me 1 or 0 for each, and
-- I order by sample_id.
SELECT sample_id, dna_sequence, species, (dna_sequence LIKE 'ATG%') AS has_start, (dna_sequence LIKE '%TAA' OR dna_sequence LIKE '%TAG' OR dna_sequence LIKE '%TGA') AS has_stop, (dna_sequence LIKE '%ATAT%') AS has_atat, (dna_sequence LIKE '%GGG%') AS has_ggg FROM Samples ORDER BY sample_id ASC;
