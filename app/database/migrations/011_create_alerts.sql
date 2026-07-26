CREATE TABLE IF NOT EXISTS alerts (
    id SERIAL PRIMARY KEY,
    level VARCHAR(20) NOT NULL,
    title VARCHAR(150) NOT NULL,
    message TEXT NOT NULL,
    guard_id INTEGER NULL,
    patrol_run_id INTEGER NULL,
    is_read BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_alert_guard FOREIGN KEY (guard_id) REFERENCES guards(id) ON DELETE
    SET NULL,
        CONSTRAINT fk_alert_patrol FOREIGN KEY (patrol_run_id) REFERENCES patrol_runs(id) ON DELETE
    SET NULL
);
CREATE INDEX idx_alert_read ON alerts(is_read);
CREATE INDEX idx_alert_date ON alerts(created_at);