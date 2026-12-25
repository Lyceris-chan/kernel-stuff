# Compare carried and upstream revisions

1. Identify the carry by subject, author, changed paths and distinctive
   function. Normalize `[PATCH …]` prefixes and punctuation. Ignore `n/m`
   numbering when matching. A CPPC series grew from 15 to 20 entries.
   Keep revision, date and Message-ID separately. Separate original mail
   from replies and read the review thread for objections or withdrawal.
2. Check the actual target tag for the change. A local object can exist
   only on an unrelated branch. Verify ancestry with sufficient history
   and compare the file contents at the tag. A higher-numbered posting
   can be older draft history for a merged commit.
3. Compare both additions **and removals**. Inspect file paths, context,
   ordering and repeated lines. A one-way set difference misses deleted
   behavior. Use `git range-diff` for comparable commit series, then read
   changed hunks. Force-pushed Salkim branches have changed hashes while
   preserving behavior.
4. Test at the insertion point with the old revision absent. Verify the
   full chain, including local fixups, after swapping in the candidate.
   A reverse match can indicate a resend. Failure both ways can mean
   partial absorption, a missing prerequisite, API drift or a real conflict.
   Resolve the cause before proposing a drop.
5. For each hit record the carried ID, old and new revisions and dates,
   source, relevant change and verdict per package. Retain the current
   patch while a newer version depends on an unavailable API.
