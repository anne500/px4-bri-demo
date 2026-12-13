# SITL automation V1: failed acceptance, preserved evidence

Run `sitl-20261213T045742Z-ihcOOz`, December 12 local. Exit 1, 62.917 seconds. PX4 actually reported Disarmed, but ANSI color reset before the word prevented the raw word-boundary regex from matching. The controller did not reach its explicit shutdown command. SIGTERM cleanup left no matching processes; PX4 returned 0 during cleanup, not verified natural command exit. ULog parsed with 86 datasets, 0 dropouts, no corruption flag, 11304 sensor and 5653 position samples. Existing logs unchanged. Five local evidence files passed SHA-256 checks. Raw logs remain local.

V2 removes ANSI CSI sequences only for matching, preserves raw console bytes, requires a commander-specific Disarmed line and scopes shutdown acknowledgement to the shutdown command. Offline regression tests added. Runtime validation pending. No claim of flight readiness or GenAI efficacy.
