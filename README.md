# Maximilian Hagl’s security portfolio

[Visit the site](https://maxhagl.github.io/) · [LinkedIn](https://www.linkedin.com/in/maximilian-hagl-drury)

I build Python tools for [reviewing package releases](https://github.com/MaxHagl/install-gate), [monitoring agent actions](https://github.com/MaxHagl/agent-sentry) and [checking tool descriptions against code](https://github.com/MaxHagl/agentic-scanner). My [S-001 study](https://github.com/MaxHagl/MaxHagl/blob/main/S001.md) compares agent reports with independent lab records.

## Splunk investigations

The two case studies follow the same Suricata capture from August 29–30, 2025. The first uses a CSV lookup. The second replays the events through a monitored file.

| Investigation | Supporting files |
| --- | --- |
| [Grouping alerts in Splunk](https://maxhagl.github.io/suricata.html) | [Count checks](check_counts.py), [lookup preparation](prepare_lookup.py), [five searches](triage.spl) |
| [Detecting an interrupted feed](https://maxhagl.github.io/monitor.html) | [Recorded monitor readings](feed-polls.csv) |

## Reproduce the alert counts

Download `flows_minimal.csv` from the [capture snapshot](https://github.com/MaxHagl/suricata-honeypot-analysis/tree/8a05c669b4f35fadb42cd905b94fe9a3bfd82922) outside the web root. With Python 3.9+ and time zone data installed, run the following from the repository directory.

```sh
python3 check_counts.py ../flows_minimal.csv
python3 prepare_lookup.py ../flows_minimal.csv > ../mh_triage_8a05c669.csv
```

Expect 165,197 events and 6,911 alerts. The two severity‑1 rows differ only in `alert.signature`. The first report explains how to load the lookup into Splunk.

## Local preview

Run `python3 -m http.server 8731 --bind 127.0.0.1` and visit [localhost](http://127.0.0.1:8731/). GitHub Pages serves the HTML directly from the main branch.
