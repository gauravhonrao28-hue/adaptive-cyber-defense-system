CREATE TABLE attacks(

id SERIAL PRIMARY KEY,

ip_address VARCHAR(50),

attack_type VARCHAR(100),

risk_score INTEGER,

created_at TIMESTAMP DEFAULT NOW()

);

CREATE TABLE blocked_ips(

id SERIAL PRIMARY KEY,

ip_address VARCHAR(50),

blocked_at TIMESTAMP DEFAULT NOW()

);