# JSON Cleanup Sprint

[![make.fun · u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/wasu-tenan/json-cleanup-dec17n/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/wasu-tenan/json-cleanup-dec17n/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

A Node.js 22 program (standard library only) that reads a JSON array of
records from stdin, keeps the first record for each `id`, sorts the
survivors by ascending numeric `id` (negatives and large safe integers
handled numerically), and writes the resulting JSON array to stdout with
every field preserved.

`main.py` writes that program as the entry text to `/output/entry.txt`.

## Approach

- One pass with a `Map` keyed by `id`: the first record seen wins, later
  duplicates are dropped, and original objects stay untouched so all
  fields survive exactly.
- Direct `<` / `>` id comparison instead of subtraction, avoiding any
  overflow concern at the safe-integer extremes.
- Exactly one output: `JSON.stringify` of the sorted array, no logging.

## Example

Input:

```json
[{"id":2,"name":"b"},{"id":-1,"name":"a"},{"id":2,"name":"dup"}]
```

Output:

```json
[{"id":-1,"name":"a"},{"id":2,"name":"b"}]
```
