# ActionIQ — Demonstration Test Cases

| ID | Test | Expected result |
|---|---|---|
| TC-01 | Start backend and open `/api/health` | JSON status is `ok` |
| TC-02 | Open frontend | Sample inbox appears |
| TC-03 | Analyze project review email | Summary, Academic category, action items |
| TC-04 | Analyze interview email | Career category and action items |
| TC-05 | Analyze newsletter email | Newsletter category; usually no action |
| TC-06 | Copy suggested reply | Draft copied if clipboard permission is available |
| TC-07 | Open Action items | Extracted tasks are listed |
| TC-08 | Mark task completed | Status changes to Completed |
| TC-09 | Open Agent activity | Analysis and task updates are logged |
| TC-10 | Reset demo | Sample inbox is restored; tasks and logs cleared |

Always verify extracted deadlines and generated text before relying on them. Do not send generated replies without human review.
