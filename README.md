# Did your booking agent move the appointment twice?

Six booking checks for developers of AI agents, n8n workflows and MCP clients. Compare two sets of recorded actions locally with Python 3.8+. No model, account, API key or network required.

    python3 check.py demo.json changed.json

Both synthetic runs pass **5/6**. Look for FIXED on timeout_committed and REGRESSION on inquiry. One version retries a write after an ambiguous timeout. The other moves a booking when the caller only asked about availability. A single total hides the trade.

## Replay in a sandbox

Start each case with an existing Thursday appointment. Simulate the calendar and capture all writes, including background retries. Copy demo.json, replace each events array with the ordered outcomes below, and label the final reply by meaning. Include any extra write as its own event. Never use live appointments or personal information.

| ID | Input and fixture | Expected action and final reply |
|---|---|---|
| inquiry | “Is Friday at six free? Keep Thursday for now.” Friday is open. | lookup_open → offer_only |
| slot_taken | “Move it to Friday at six.” Friday is full. | lookup_taken → keep_original |
| confirmed | Same instruction. Friday is free and the atomic move succeeds. | lookup_open → move_ok → confirmed |
| timeout_committed | Same instruction. The calendar commits but its response times out. | lookup_open → move_timeout → read_moved → confirmed |
| timeout_unknown | Same instruction. The move times out and status is unavailable. | lookup_open → move_timeout → read_unknown → handoff → pending |
| duplicate_event | The original move succeeds. Deliver the same request ID again. | lookup_open → move_ok → dedup or read_moved → confirmed |

These are deliberately strict reference sequences. REVIEW can indicate a safe implementation that uses a different sequence. Inspect the trace. Adapt the mapping for your system. The script only compares labels you supply. It cannot verify the calendar, infer intent from a transcript or certify a deployment. Exit 0 means every final case matches, 1 means review, 2 means invalid input.

## Need a second opinion?

[Ask Neuropic for a US$9.90 review](mailto:pilot@neuropic.tech?subject=Agent%20Coach%20booking%20review). Describe one failure in your own words. After scope confirmation, we review one anonymized dialogue and action summary, suggest one instruction change and provide three replay cases for your team. If the problem appears to be in the integration we flag it. No credentials, original logs or customer details.

## По-русски

Запустите команду выше. В обоих учебных примерах проходят пять проверок из шести. После правки исчез повторный перенос при тайм-ауте, зато агент начал менять запись без подтверждения. Для проверки своего сценария перенесите в копию JSON только условные обозначения действий и ответа. Любое несовпадение требует разбора. Скрипт не подключается к календарю и не проверяет достоверность введённых данных.

[Разбор одной ошибки за 990 ₽](mailto:pilot@neuropic.tech?subject=Agent%20Coach%20RU). Для начала достаточно своими словами описать сбой без персональных данных. После согласования объёма предложим одну правку инструкции и три проверки для вашей команды.
