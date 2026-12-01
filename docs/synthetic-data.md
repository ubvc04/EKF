# Synthetic Data Documentation

**DEMONSTRATION DATA ONLY.** All TechNova Solutions data is fictional and synthetic. It does not represent actual LTM policies, employees, systems, tickets, or conversations.

## Generated Dataset
Located in `sample-data/`:
- 10 HR policy/handbook docs
- 10 IT troubleshooting docs
- 5 security policy docs
- 5 project docs
- 5 employee handbook docs
- 20 internal conversations
- 15 employee records
- 5 departments
- 5 projects
- 10 IT support tickets

## Interconnected Scenario
VPN scenario connects: Evan Employee (Engineering) -> VPN issue -> IT-001 Troubleshooting Guide -> C-001/C-002 conversations -> Network Support team -> NetSafe VPN project -> TKT-1001.

## Regenerate
```bash
python sample-data/scripts/generate_demo_data.py
```
