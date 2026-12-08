CREATE TABLE businesses (
    business_id INTEGER PRIMARY KEY,
    business_name VARCHAR(100) NOT NULL,
    city VARCHAR(50) NOT NULL,
    industry VARCHAR(50) NOT NULL,
    website VARCHAR(255)
);

CREATE TABLE observations (
    observation_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    business_id INTEGER NOT NULL,
    source VARCHAR(100) NOT NULL,
    observed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_business
        FOREIGN KEY (business_id)
        REFERENCES businesses(business_id)
);