// Synthetic TechNova Solutions graph seed (DEMONSTRATION DATA)
MERGE (it:Department {name:'IT'}) SET it.head='Ava Admin';
MERGE (net:Department {name:'Network Support'}) SET net.head='Noah Nair';
MERGE (hr:Department {name:'HR'}) SET hr.head='Harper HR';
MERGE (sec:Department {name:'Security'}) SET sec.head='Samir Sec';
MERGE (eng:Department {name:'Engineering'}) SET eng.head='Priya Patil';

MERGE (e1:Employee {id:'E002'}) SET e1.name='Evan Employee', e1.email='employee@technova.demo';
MERGE (e2:Employee {id:'E006'}) SET e2.name='Priya Patil', e2.email='priya.patil@technova.demo';
MERGE (e3:Employee {id:'E004'}) SET e3.name='Noah Nair', e3.email='noah.nair@technova.demo';
MERGE (e1)-[:BELONGS_TO]->(eng);
MERGE (e2)-[:BELONGS_TO]->(eng);
MERGE (e3)-[:BELONGS_TO]->(net);
MERGE (e1)-[:REPORTS_TO]->(e2);

MERGE (p1:Project {id:'P-ATLAS'}) SET p1.name='Project Atlas', p1.owner='Priya Patil';
MERGE (p5:Project {id:'P-NETSAFE'}) SET p5.name='NetSafe VPN', p5.owner='Noah Nair';
MERGE (e2)-[:OWNS]->(p1);
MERGE (e3)-[:OWNS]->(p5);
MERGE (p1)-[:MANAGED_BY]->(eng);
MERGE (p5)-[:MANAGED_BY]->(net);

MERGE (t1:Ticket {ticketId:'TKT-1001'}) SET t1.title='VPN connection fails after client update', t1.status='Open', t1.assignedTeam='Network Support';
MERGE (t1)-[:REQUESTED_BY]->(e1);
MERGE (t1)-[:ASSIGNED_TO]->(net);
MERGE (t1)-[:RELATED_TO]->(p5);

MERGE (pol:Policy {id:'SEC-001'}) SET pol.name='Access Control Policy';
MERGE (pol)-[:APPLIES_TO]->(sec);
MERGE (pol)-[:APPLIES_TO]->(eng);
