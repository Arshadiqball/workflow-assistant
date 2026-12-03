# Workflow Assistant

A workflow planner. It writes the two actions a worker should run: create the CRM record, then assign the task.

Turn an enquiry into a CRM create and a task assignment, without calling those systems.

## Features

- Email and need are required.
- The CRM action carries the email and the need.
- The task owner defaults to sales.
- The plan is data. It does not perform the actions.

## Quick start

```bash
python workflow_assistant.py
python test_workflow_assistant.py
```

## Example

```python
from workflow_assistant import plan
print(plan({'email':'a@b.co','need':'New booking site'})['actions'][0]['op'])
```

## How it fits together

The order is fixed: create the record, then assign the task, so the task can point at a record that exists. Replace the owner when the enquiry names one.

## Limits

This does not connect to a CRM or a task tool. Run the actions in your integration after you accept the plan.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys, and it does not promise revenue.

## License

MIT
