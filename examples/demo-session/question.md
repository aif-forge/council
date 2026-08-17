Decision moment: 2026-03-30. Anything that happened or became known after this date is not part of the
facts block.

Working definition: "the isolation change" means raising the six identified transactions from READ
COMMITTED to SERIALIZABLE in configuration, without touching application code. "The rewrite" means
replacing the read-modify-write pattern at those six call sites with a single atomic UPDATE.

Question: should the isolation change be applied to production before the seasonal peak?

Options that deserve pricing include: apply the isolation change now and accept the measured
throughput cost; do the rewrite instead and leave isolation alone; do neither before the peak and
revisit afterwards; apply the isolation change only to the two covered call sites; add alerting on the
corruption condition first and decide once the real rate under load is known; raise capacity so that
the 18 percent throughput cost no longer matters at peak; and do the rewrite for the four uncovered
call sites while applying the isolation change to the two covered ones.
