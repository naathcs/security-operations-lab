DROP TABLE IF EXISTS security_events;
CREATE TABLE security_events (
    event_id VARCHAR(20) PRIMARY KEY,
    event_time TIMESTAMP NOT NULL,
    event_type VARCHAR(20) NOT NULL,
    host VARCHAR(60) NOT NULL,
    username VARCHAR(100) NOT NULL,
    source_ip INET,
    action VARCHAR(30) NOT NULL,
    details TEXT NOT NULL,
    severity VARCHAR(20) NOT NULL CHECK (severity IN ('low','medium','high','critical'))
);
CREATE INDEX idx_events_time ON security_events(event_time);
CREATE INDEX idx_events_user ON security_events(username);
CREATE INDEX idx_events_host ON security_events(host);
CREATE INDEX idx_events_type_action ON security_events(event_type, action);

CREATE TABLE assets (
    hostname VARCHAR(60) PRIMARY KEY,
    department VARCHAR(60) NOT NULL,
    platform VARCHAR(40) NOT NULL,
    private_ip INET,
    assigned_user VARCHAR(100),
    asset_status VARCHAR(30) NOT NULL
);

CREATE TABLE alerts (
    alert_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    alert_name VARCHAR(120) NOT NULL,
    first_seen TIMESTAMP NOT NULL,
    last_seen TIMESTAMP NOT NULL,
    severity VARCHAR(20) NOT NULL,
    status VARCHAR(30) NOT NULL DEFAULT 'New',
    analyst_notes TEXT
);
