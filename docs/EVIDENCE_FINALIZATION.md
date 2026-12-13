# Shared evidence finalization V1

New build, tests and SITL runs install an EXIT trap after run creation. The finalizer preserves execution status, checks required nonempty records on success, creates a SHA-256 manifest without overwriting existing records, and verifies exact inventory and digests. Missing required records block success. Failed runs retain available evidence. Existing manifests and historical runs are unchanged. This is a local integrity mechanism, not cryptographic authentication or immutable storage. Abrupt process termination, disk failure and concurrent mutation can prevent complete finalization. Offline fixtures test inventory integrity, not semantic validity of PX4 output. Clean-build, concurrency and partitioned scripts retain their existing finalizers until separately migrated.

Run `python3 scripts/test_finalize_evidence.py`. Runtime integration remains unverified until a new experiment is executed.
