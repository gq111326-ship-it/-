# Bridge JSON Protocol v1

Task format `inbox/<task-id>.json`:

```json
{"schema_version":"1.0","task_id":"MAIYA-YYYYMMDD-001","created_at":"ISO-8601","from":"chatgpt","to":"grokbot","title":"Task name","goal":"Outcome","inputs":{},"constraints":["Read only"],"output_file":"outbox/MAIYA-YYYYMMDD-001.json"}
```

Result format `outbox/<task-id>.json`:

```json
{"schema_version":"1.0","task_id":"MAIYA-YYYYMMDD-001","from":"grokbot","to":"chatgpt","status":"completed","finished_at":"ISO-8601","summary":"Evidence based outcome","data":{},"sources":[],"limitations":[],"report_files":[],"recommended_next_step":"..."}
```

Valid statuses: `completed`, `blocked`, `failed`. Put unavailable information in `limitations`, not invented or zero values. Provide URLs, access times and an indication of public versus account-owner analytics. Each new task uses a new ID; never change an existing task request.
