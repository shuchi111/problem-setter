# Qwen runs

Model: Qwen3-235B-A22B-2507 on https://chat.qwen.ai/  
Thinking: off  
Prompt: paste `problem.md`, ask for Python under the limits.

| Run | Link | Bug |
|-----|------|-----|
| 1 | https://chat.qwen.ai/share/PLACEHOLDER_RUN_01 | counts subarrays (`run_01.py`) |
| 2 | https://chat.qwen.ai/share/PLACEHOLDER_RUN_02 | greedy longest prefix (`run_02.py`) |
| 3 | https://chat.qwen.ai/share/PLACEHOLDER_RUN_03 | DP, adjacent only (`run_03.py`) |

Swap in your real share URLs.

## Fails on official tests

| Script | Test | Want | Got |
|--------|------|------|-----|
| run_01.py | 1.in | 4 | 6 |
| run_02.py | 1.in | 4 | 1 |
| run_03.py | 8.in | 3 | 4 |

```bash
python qwen/run_01.py < test_cases/1.in
python qwen/run_02.py < test_cases/1.in
python qwen/run_03.py < test_cases/8.in
```
