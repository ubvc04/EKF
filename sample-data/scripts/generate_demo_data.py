import json, os, textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "documents"
CONV = ROOT / "conversations"
ORG = ROOT / "organization"
TICKETS = ROOT / "tickets"
for p in [DOCS/"hr", DOCS/"it", DOCS/"security", DOCS/"projects", DOCS/"handbook", CONV, ORG, TICKETS]:
    p.mkdir(parents=True, exist_ok=True)

LABEL = "DEMONSTRATION DATA - TechNova Solutions (synthetic). Not actual LTM policy."

departments = [
    {"id":"D-IT","name":"IT","head":"Ava Admin","location":"Bangalore","responsibilities":["Identity and access","Endpoint support","IT operations"]},
    {"id":"D-NET","name":"Network Support","head":"Noah Nair","location":"Bangalore","responsibilities":["VPN","Network connectivity","Firewall escalations"]},
    {"id":"D-HR","name":"HR","head":"Harper HR","location":"Hyderabad","responsibilities":["Leave policy","Onboarding","Employee relations"]},
    {"id":"D-SEC","name":"Security","head":"Samir Sec","location":"Pune","responsibilities":["Security policy","Incident response","Access reviews"]},
    {"id":"D-ENG","name":"Engineering","head":"Priya Patil","location":"Bangalore","responsibilities":["Product engineering","Project delivery","Platform maintenance"]},
]

employees = [
    {"id":"E001","name":"Ava Admin","email":"admin@technova.demo","department":"IT","role":"ADMIN","manager":"","title":"IT Director"},
    {"id":"E002","name":"Evan Employee","email":"employee@technova.demo","department":"Engineering","role":"EMPLOYEE","manager":"Priya Patil","title":"Software Engineer"},
    {"id":"E003","name":"Harper HR","email":"hr@technova.demo","department":"HR","role":"EMPLOYEE","manager":"","title":"HR Manager"},
    {"id":"E004","name":"Noah Nair","email":"noah.nair@technova.demo","department":"Network Support","role":"EMPLOYEE","manager":"Ava Admin","title":"Network Lead"},
    {"id":"E005","name":"Samir Sec","email":"samir.sec@technova.demo","department":"Security","role":"EMPLOYEE","manager":"","title":"Security Manager"},
    {"id":"E006","name":"Priya Patil","email":"priya.patil@technova.demo","department":"Engineering","role":"EMPLOYEE","manager":"","title":"Engineering Manager"},
    {"id":"E007","name":"Ravi Kumar","email":"ravi.kumar@technova.demo","department":"Engineering","role":"EMPLOYEE","manager":"Priya Patil","title":"DevOps Engineer"},
    {"id":"E008","name":"Maya Iyer","email":"maya.iyer@technova.demo","department":"IT","role":"EMPLOYEE","manager":"Ava Admin","title":"IT Support Analyst"},
    {"id":"E009","name":"Kiran Rao","email":"kiran.rao@technova.demo","department":"Network Support","role":"EMPLOYEE","manager":"Noah Nair","title":"Network Engineer"},
    {"id":"E010","name":"Lina Das","email":"lina.das@technova.demo","department":"HR","role":"EMPLOYEE","manager":"Harper HR","title":"HR Specialist"},
    {"id":"E011","name":"Arjun Mehta","email":"arjun.mehta@technova.demo","department":"Security","role":"EMPLOYEE","manager":"Samir Sec","title":"Security Analyst"},
    {"id":"E012","name":"Neha Shah","email":"neha.shah@technova.demo","department":"Engineering","role":"EMPLOYEE","manager":"Priya Patil","title":"QA Engineer"},
    {"id":"E013","name":"Tom Lee","email":"tom.lee@technova.demo","department":"IT","role":"EMPLOYEE","manager":"Ava Admin","title":"Identity Admin"},
    {"id":"E014","name":"Sara Kim","email":"sara.kim@technova.demo","department":"Engineering","role":"EMPLOYEE","manager":"Priya Patil","title":"Product Owner"},
    {"id":"E015","name":"Dev Patel","email":"dev.patel@technova.demo","department":"Network Support","role":"EMPLOYEE","manager":"Noah Nair","title":"Support Engineer"},
]

projects = [
    {"id":"P-ATLAS","name":"Project Atlas","department":"Engineering","owner":"Priya Patil","team":"Atlas Squad","status":"Active","description":"Internal knowledge and workflow platform modernization."},
    {"id":"P-NOVA","name":"NovaPortal","department":"Engineering","owner":"Sara Kim","team":"Portal Team","status":"Active","description":"Employee self-service portal."},
    {"id":"P-SENTINEL","name":"Sentinel IAM","department":"Security","owner":"Samir Sec","team":"Security Team","status":"Active","description":"Identity and access hardening initiative."},
    {"id":"P-PULSE","name":"Pulse HR","department":"HR","owner":"Harper HR","team":"HR Ops","status":"Active","description":"HR process automation and policy hub."},
    {"id":"P-NETSAFE","name":"NetSafe VPN","department":"Network Support","owner":"Noah Nair","team":"Network Support","status":"Active","description":"VPN reliability and remote access improvements."},
]

support_teams = [
    {"name":"Network Support","contact":"network-support@technova.demo","handles":["vpn","network","connectivity","firewall"],"department":"Network Support"},
    {"name":"IT Helpdesk","contact":"helpdesk@technova.demo","handles":["password","login","laptop","email","access"],"department":"IT"},
    {"name":"Security Operations","contact":"secops@technova.demo","handles":["security incident","phishing","access review","mfa"],"department":"Security"},
    {"name":"HR Operations","contact":"hr-ops@technova.demo","handles":["leave","onboarding","policy","benefits"],"department":"HR"},
]

tickets = [
    {"ticket_id":"TKT-1001","title":"VPN connection fails after client update","requester_email":"employee@technova.demo","requester_name":"Evan Employee","department":"Engineering","assigned_team":"Network Support","status":"Open","priority":"High","application":"GlobalProtect VPN","created_at":"2026-11-20","summary":"User cannot connect to VPN after updating client; MFA succeeds but tunnel drops."},
    {"ticket_id":"TKT-1002","title":"Password reset locked","requester_email":"maya.iyer@technova.demo","requester_name":"Maya Iyer","department":"IT","assigned_team":"IT Helpdesk","status":"In Progress","priority":"Medium","application":"SSO Portal","created_at":"2026-11-21","summary":"Account locked after multiple reset attempts."},
    {"ticket_id":"TKT-1003","title":"Remote access approval pending","requester_email":"ravi.kumar@technova.demo","requester_name":"Ravi Kumar","department":"Engineering","assigned_team":"Security Operations","status":"Pending Approval","priority":"Medium","application":"VPN","created_at":"2026-11-18","summary":"Needs manager and security approval for remote admin VPN access."},
    {"ticket_id":"TKT-1004","title":"Email MFA not syncing","requester_email":"lina.das@technova.demo","requester_name":"Lina Das","department":"HR","assigned_team":"IT Helpdesk","status":"Open","priority":"Low","application":"MFA","created_at":"2026-11-22","summary":"MFA codes delayed on mobile device."},
    {"ticket_id":"TKT-1005","title":"Project Atlas access request","requester_email":"neha.shah@technova.demo","requester_name":"Neha Shah","department":"Engineering","assigned_team":"Security Operations","status":"Open","priority":"Medium","application":"Project Atlas","created_at":"2026-11-19","summary":"Needs role-based access to Project Atlas staging environment."},
    {"ticket_id":"TKT-1006","title":"VPN slow performance","requester_email":"dev.patel@technova.demo","requester_name":"Dev Patel","department":"Network Support","assigned_team":"Network Support","status":"Resolved","priority":"Medium","application":"GlobalProtect VPN","created_at":"2026-11-15","summary":"Latency issue resolved by switching gateway."},
    {"ticket_id":"TKT-1007","title":"Onboarding laptop setup","requester_email":"tom.lee@technova.demo","requester_name":"Tom Lee","department":"IT","assigned_team":"IT Helpdesk","status":"Resolved","priority":"Low","application":"Endpoint","created_at":"2026-11-10","summary":"New hire laptop configured."},
    {"ticket_id":"TKT-1008","title":"Phishing email report","requester_email":"harper.hr@technova.demo","requester_name":"Harper HR","department":"HR","assigned_team":"Security Operations","status":"Investigating","priority":"High","application":"Email","created_at":"2026-11-23","summary":"Reported suspicious email; secops investigating."},
    {"ticket_id":"TKT-1009","title":"Cannot access NovaPortal","requester_email":"sara.kim@technova.demo","requester_name":"Sara Kim","department":"Engineering","assigned_team":"IT Helpdesk","status":"Open","priority":"Medium","application":"NovaPortal","created_at":"2026-11-24","summary":"SSO login loop on NovaPortal."},
    {"ticket_id":"TKT-1010","title":"VPN certificate expired","requester_email":"kiran.rao@technova.demo","requester_name":"Kiran Rao","department":"Network Support","assigned_team":"Network Support","status":"Open","priority":"High","application":"GlobalProtect VPN","created_at":"2026-11-25","summary":"Client certificate expired; requires reissue and validation."},
]

def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")

def write_doc(folder, name, title, dept, source_type, content):
    p = DOCS / folder / name
    body = f"{title}\n{LABEL}\nDepartment: {dept}\nSource Type: {source_type}\n\n{content.strip()}\n"
    p.write_text(body, encoding="utf-8")
    return {"title": title, "path": str(p.relative_to(ROOT)), "department": dept, "source_type": source_type, "summary": content.strip().splitlines()[0][:180]}

index = []

# HR docs (10)
hr_docs = [
("HR-001-Leave-Policy.txt","Leave Policy","HR","policy","Employees must submit planned leave requests at least 5 business days in advance through NovaPortal. Emergency leave should be reported to manager and HR Operations within 24 hours. Leave balances are tracked in Pulse HR."),
("HR-002-Remote-Work-Policy.txt","Remote Work Policy","HR","policy","TechNova Solutions allows hybrid remote work with manager approval. Employees must be available during core hours 10:00-16:00 local time. VPN and approved devices are required for remote access to internal systems."),
("HR-003-Onboarding-Process.txt","Employee Onboarding Process","HR","handbook","New employees complete onboarding in NovaPortal within 7 days. IT provisions accounts, Security assigns required training, and managers assign a buddy. HR Operations owns onboarding checklist completion."),
("HR-004-Code-of-Conduct.txt","Code of Conduct","HR","policy","Employees must act professionally, protect confidential information, and report concerns to HR or Security. Violations may result in disciplinary action."),
("HR-005-Performance-Review.txt","Performance Review Policy","HR","policy","Performance reviews occur twice yearly. Managers document goals, feedback, and development plans in Pulse HR. Employees may add self-assessment comments."),
("HR-006-Benefits-Overview.txt","Benefits Overview","HR","handbook","Benefits include health insurance, wellness allowance, and learning budget. Eligibility details are maintained by HR Operations. Contact hr-ops@technova.demo for questions."),
("HR-007-Time-Off-Holiday.txt","Holiday Calendar and Time Off","HR","policy","Holiday calendars are published annually by HR. Unused leave carryover limits require manager approval and must comply with local policy."),
("HR-008-Employee-Exit.txt","Employee Exit Procedure","HR","policy","Managers initiate exit checklist. IT disables access within 24 hours of departure. HR conducts exit interview and confirms asset return."),
("HR-009-Training-Policy.txt","Training and Compliance Policy","HR","policy","Security awareness training is mandatory annually. Role-specific training is assigned by department managers and tracked in NovaPortal."),
("HR-010-Grievance-Process.txt","Grievance Reporting Process","HR","policy","Employees can report grievances confidentially to HR Operations. HR acknowledges within 2 business days and investigates according to the grievance procedure."),
]
for f,t,d,st,c in hr_docs: index.append(write_doc("hr",f,t,d,st,c))

# IT docs (10)
it_docs = [
("IT-001-VPN-Troubleshooting.txt","VPN Troubleshooting Guide","Network Support","it_guide","If VPN is not working: 1) Verify username/password and MFA. 2) Update GlobalProtect VPN client to latest approved version. 3) Check internet connectivity. 4) Restart VPN service/device. 5) If issue persists, raise ticket with Network Support. Include error message, client version, and timestamp."),
("IT-002-Password-Reset.txt","Password Reset Guide","IT","it_guide","Use SSO self-service password reset first. If locked out, contact IT Helpdesk after identity verification. Do not share OTPs or passwords. Password reset tickets should include employee ID and contact method."),
("IT-003-Email-Setup.txt","Email and MFA Setup","IT","it_guide","New users enroll in MFA during onboarding. If MFA codes are delayed, verify device time sync and re-register authenticator. Escalate to IT Helpdesk if unresolved."),
("IT-004-Device-Compliance.txt","Device Compliance Checklist","IT","it_guide","Company devices must have disk encryption, EDR agent, latest patches, and approved VPN client. Non-compliant devices may be blocked from remote access."),
("IT-005-NovaPortal-Access.txt","NovaPortal Access Troubleshooting","IT","it_guide","For NovaPortal login loops, clear browser cache, verify SSO account is active, and confirm MFA. If issue persists, raise ticket with IT Helpdesk and include screenshot."),
("IT-006-VPN-Access-Request.txt","VPN Access Request Procedure","Network Support","it_guide","VPN access requires manager approval and Security review for privileged access. Standard access is provisioned by Network Support within 2 business days after approval."),
("IT-007-Ticket-Escalation.txt","IT Ticket Escalation Matrix","IT","it_guide","Password/login: IT Helpdesk. VPN/network: Network Support. Security incidents/phishing: Security Operations. HR systems: HR Operations. Escalate P1 incidents immediately via on-call."),
("IT-008-Endpoint-Support.txt","Endpoint Support Guide","IT","it_guide","Collect device name, OS version, logs, and error screenshots before remote support session. Endpoint Support handles laptop performance, updates, and approved software installs."),
("IT-009-SSO-Troubleshooting.txt","SSO Troubleshooting Guide","IT","it_guide","Check account active status, group membership, and MFA enrollment. For application-specific access, confirm role assignment and manager approval."),
("IT-010-Network-Outage.txt","Network Outage Procedure","Network Support","it_guide","During outages, Network Support posts status updates in internal channel and updates incident ticket. Employees should avoid repeated reconnect attempts and follow status page."),
]
for f,t,d,st,c in it_docs: index.append(write_doc("it",f,t,d,st,c))

# Security (5)
sec_docs = [
("SEC-001-Access-Control.txt","Access Control Policy","Security","security","Access follows least privilege. Privileged VPN/admin access requires manager and Security approval. Quarterly access reviews are mandatory for sensitive systems."),
("SEC-002-Incident-Response.txt","Security Incident Response","Security","security","Report suspected incidents immediately to Security Operations. Phishing emails must be reported using the Report Phishing button or secops@technova.demo. Do not forward malicious content."),
("SEC-003-Data-Classification.txt","Data Classification Policy","Security","security","Data is classified as Public, Internal, Confidential, or Restricted. Confidential and Restricted data must not be shared in unauthorized channels or uploaded to unapproved tools."),
("SEC-004-Acceptable-Use.txt","Acceptable Use Policy","Security","security","Use company systems for authorized business purposes. Do not install unapproved software. Protect credentials and lock devices when unattended."),
("SEC-005-MFA-Policy.txt","MFA and Authentication Policy","Security","security","MFA is required for VPN, email, and privileged systems. Users must report lost MFA devices to IT Helpdesk immediately. Exceptions require Security approval."),
]
for f,t,d,st,c in sec_docs: index.append(write_doc("security",f,t,d,st,c))

# Project docs (5)
proj_docs = [
("PRJ-001-Project-Atlas.txt","Project Atlas Overview","Engineering","project","Project Atlas is an internal knowledge and workflow modernization project owned by Priya Patil (Engineering Manager). Atlas Squad includes Ravi Kumar, Neha Shah, and Sara Kim. It handles sensitive internal documentation and requires access control and audit logging."),
("PRJ-002-NovaPortal.txt","NovaPortal Overview","Engineering","project","NovaPortal is the employee self-service portal owned by Sara Kim. It supports leave requests, onboarding checklists, and policy access. IT Helpdesk handles login issues; HR Operations handles policy/process content."),
("PRJ-003-Sentinel-IAM.txt","Sentinel IAM Overview","Security","project","Sentinel IAM is a security initiative owned by Samir Sec. It focuses on MFA enforcement, access reviews, and privileged access workflows. Network Support and IT coordinate implementation."),
("PRJ-004-Pulse-HR.txt","Pulse HR Overview","HR","project","Pulse HR is owned by Harper HR. It manages leave balances, performance reviews, and HR process automation. HR Operations is the primary support team."),
("PRJ-005-NetSafe-VPN.txt","NetSafe VPN Overview","Network Support","project","NetSafe VPN is owned by Noah Nair. Goal: improve VPN reliability and remote access. Network Support handles VPN incidents and coordinates with Security for access approvals."),
]
for f,t,d,st,c in proj_docs: index.append(write_doc("projects",f,t,d,st,c))

# Handbook (5)
handbook_docs = [
("HB-001-Employee-Handbook.txt","Employee Handbook - Welcome","HR","handbook","Welcome to TechNova Solutions. This handbook is synthetic demo content. Employees should use NovaPortal for HR requests, IT Helpdesk for technical issues, and Security Operations for security incidents."),
("HB-002-Communication-Guidelines.txt","Communication Guidelines","HR","handbook","Use official channels for policy and approval requests. Informal chat messages are not authoritative policy. Confirm critical decisions in documented systems."),
("HB-003-Remote-Work-Handbook.txt","Remote Work Handbook","HR","handbook","Remote workers must use approved VPN, secure Wi-Fi, and company-managed devices. Report connectivity issues to Network Support and security concerns to Security Operations."),
("HB-004-IT-Self-Service.txt","IT Self-Service Handbook","IT","handbook","Common self-service actions: password reset, MFA re-registration, VPN client update, NovaPortal access checks. Escalate unresolved issues via ticketing."),
("HB-005-Security-Essentials.txt","Security Essentials Handbook","Security","handbook","Always verify sender identity, use MFA, and report suspicious activity. Never share credentials. Follow data classification and acceptable use policies."),
]
for f,t,d,st,c in handbook_docs: index.append(write_doc("handbook",f,t,d,st,c))

write_json(DOCS/"index.json", index)

# Conversations (20)
conversations = []
conv_templates = [
    ("C-001","VPN not working after update","IT","Network Support",["Evan Employee","Maya Iyer"],[
        ("Evan Employee","My VPN stopped working after I updated GlobalProtect."),
        ("Maya Iyer","Please confirm MFA succeeded and share the client version."),
        ("Evan Employee","MFA succeeded, client is 6.2.1, tunnel drops immediately."),
        ("Maya Iyer","Try reinstalling the latest approved client and reboot. If it persists, I will route to Network Support."),
    ],["Reinstall VPN client","Escalate to Network Support if unresolved"]),
    ("C-002","VPN ticket follow-up","Network Support","Network Support",["Evan Employee","Noah Nair"],[
        ("Evan Employee","I reinstalled VPN but still cannot connect."),
        ("Noah Nair","I see TKT-1001 is open. We are checking gateway logs."),
        ("Noah Nair","Please keep the ticket updated; do not use unapproved VPN clients."),
    ],["Update TKT-1001","Use approved VPN client"]),
    ("C-003","Remote work policy question","HR","HR",["Evan Employee","Harper HR"],[
        ("Evan Employee","Can I work remotely two days a week?"),
        ("Harper HR","Hybrid remote work is allowed with manager approval. Check the Remote Work Policy in NovaPortal."),
        ("Evan Employee","Do I need VPN?"),
        ("Harper HR","Yes, use approved VPN and company-managed device for internal systems."),
    ],["Get manager approval","Follow remote work policy"]),
    ("C-004","Password reset issue","IT","IT",["Lina Das","Maya Iyer"],[
        ("Lina Das","I am locked out after password reset attempts."),
        ("Maya Iyer","Use self-service reset after identity verification. I can unlock your account if needed."),
        ("Lina Das","Please unlock it."),
        ("Maya Iyer","Ticket TKT-1002 is in progress."),
    ],["Verify identity","Track TKT-1002"]),
    ("C-005","Project Atlas access","Engineering","Security",["Neha Shah","Samir Sec"],[
        ("Neha Shah","I need access to Project Atlas staging."),
        ("Samir Sec","Access requires manager approval and least-privilege role assignment."),
        ("Neha Shah","Manager approved. Ticket is TKT-1005."),
        ("Samir Sec","Security Ops will review the request."),
    ],["Review TKT-1005","Grant least-privilege access"]),
]
# generate remaining 15 by varying topics
more = [
    ("C-006","NovaPortal login loop","IT","IT",["Sara Kim","Tom Lee"],[("Sara Kim","NovaPortal keeps redirecting after SSO."),("Tom Lee","Clear cache and check SSO group membership. If needed open ticket."),("Sara Kim","I opened TKT-1009.")],["Check SSO","Track TKT-1009"]),
    ("C-007","Phishing report","Security","Security",["Harper HR","Arjun Mehta"],[("Harper HR","I got a suspicious email asking for credentials."),("Arjun Mehta","Report it via phishing button, do not click links. We created TKT-1008.")],["Investigate phishing","User awareness"]),
    ("C-008","Leave request timing","HR","HR",["Ravi Kumar","Lina Das"],[("Ravi Kumar","How early should I submit leave?"),("Lina Das","Planned leave should be submitted at least 5 business days in advance in NovaPortal.")],["Submit leave in NovaPortal"]),
    ("C-009","MFA delay","IT","IT",["Lina Das","Maya Iyer"],[("Lina Das","MFA codes arrive late."),("Maya Iyer","Check device time sync and re-register authenticator. Ticket TKT-1004 is open.")],["Resync MFA","Track TKT-1004"]),
    ("C-010","VPN certificate expired","Network Support","Network Support",["Kiran Rao","Noah Nair"],[("Kiran Rao","My VPN cert expired."),("Noah Nair","We need to reissue certificate. TKT-1010 is open.")],["Reissue certificate","Track TKT-1010"]),
    ("C-011","Onboarding checklist","HR","HR",["Neha Shah","Harper HR"],[("Neha Shah","Where is onboarding checklist?"),("Harper HR","In NovaPortal, complete within 7 days. IT and Security tasks are included.")],["Complete onboarding checklist"]),
    ("C-012","Project Atlas owner","Engineering","Engineering",["Evan Employee","Priya Patil"],[("Evan Employee","Who owns Project Atlas?"),("Priya Patil","I own Project Atlas. Sara Kim is product owner; Ravi and Neha are on Atlas Squad.")],["Contact Atlas owner"]),
    ("C-013","VPN approval","Security","Security",["Ravi Kumar","Samir Sec"],[("Ravi Kumar","I need privileged VPN access."),("Samir Sec","Privileged VPN access requires manager and Security approval. TKT-1003 is pending approval.")],["Obtain approvals"]),
    ("C-014","Device compliance","IT","IT",["Dev Patel","Tom Lee"],[("Dev Patel","My laptop says non-compliant."),("Tom Lee","Check encryption, EDR, patches, and VPN client version per Device Compliance Checklist.")],["Remediate compliance"]),
    ("C-015","HR grievance","HR","HR",["Evan Employee","Harper HR"],[("Evan Employee","How do I report a grievance?"),("Harper HR","Report confidentially to HR Operations. We acknowledge within 2 business days.")],["Contact HR Operations"]),
    ("C-016","Security training","Security","Security",["Maya Iyer","Arjun Mehta"],[("Maya Iyer","Is security training mandatory?"),("Arjun Mehta","Yes, annually. It's tracked in NovaPortal.")],["Complete training"]),
    ("C-017","Network outage status","Network Support","Network Support",["Evan Employee","Noah Nair"],[("Evan Employee","Is there a VPN outage?"),("Noah Nair","Check status updates from Network Support. Avoid repeated reconnect attempts during outage.")],["Monitor status"]),
    ("C-018","NovaPortal policy location","HR","HR",["Dev Patel","Lina Das"],[("Dev Patel","Where can I find HR policies?"),("Lina Das","NovaPortal policy hub and Pulse HR related workflows.")],["Use NovaPortal"]),
    ("C-019","Project NetSafe VPN","Network Support","Engineering",["Ravi Kumar","Noah Nair"],[("Ravi Kumar","Who handles NetSafe VPN?"),("Noah Nair","I own NetSafe VPN in Network Support. We coordinate with Security for approvals.")],["Contact Network Support"]),
    ("C-020","Access review reminder","Security","Security",["Priya Patil","Samir Sec"],[("Priya Patil","When are access reviews due?"),("Samir Sec","Quarterly for sensitive systems per Access Control Policy.")],["Complete access review"]),
]
for t in conv_templates + more:
    cid,title,dept,team,participants,msgs,actions = t
    conversations.append({
        "id": cid, "title": title, "department": dept, "support_team": team,
        "participants": participants,
        "messages": [{"sender": s, "content": c} for s,c in msgs],
        "action_items": actions,
        "source_type": "conversation",
        "synthetic_data_notice": LABEL,
        "access_roles": ["EMPLOYEE","ADMIN"],
        "access_departments": []
    })
write_json(CONV/"conversations.json", conversations)

write_json(ORG/"departments.json", departments)
write_json(ORG/"employees.json", employees)
write_json(ORG/"projects.json", projects)
write_json(ORG/"support_teams.json", support_teams)
write_json(TICKETS/"it_tickets.json", tickets)

# simple loaders placeholders (real scripts later) - create basic ones
(ROOT/"scripts"/"load_postgres.py").write_text('"""Placeholder: load synthetic org/ticket/conversation metadata into PostgreSQL.\nImplement with SQLAlchemy/psycopg after DB schema is finalized.\n"""\nprint("Load script placeholder - run after Phase 2 migrations.")\n', encoding='utf-8')
(ROOT/"scripts"/"load_neo4j.py").write_text('"""Placeholder: load synthetic graph data into Neo4j (Phase 9)."""\nprint("Neo4j loader placeholder - Phase 9")\n', encoding='utf-8')

print(f"Generated: {len(index)} docs, {len(conversations)} conversations, {len(employees)} employees, {len(departments)} departments, {len(projects)} projects, {len(tickets)} tickets")
