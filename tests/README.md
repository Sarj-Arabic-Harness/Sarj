# Runtime, benchmark and integration tests

Run `uv run python -m unittest discover -s tests -v` from the repository root.
These tests validate environment transitions, protocol boundaries and graders with
authored actions. They are not model-performance evaluations or independent human reviews. Framework tests also exercise Inspect's mock provider, local loopback HTTP fixtures for hosted/local SDK transports, SDK retry/error handling, bounded simulator implementations, external controllers, pack registration and parity with the pinned team engine. No hosted inference or real clinic is contacted.
