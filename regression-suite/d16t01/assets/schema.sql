CREATE TABLE records (
  row_id INTEGER PRIMARY KEY,
  age INTEGER NOT NULL CHECK (typeof(age)='integer' AND age >= 0),
  zip TEXT NOT NULL CHECK (length(zip) > 0)
);
CREATE TABLE policy (
  k INTEGER NOT NULL CHECK (typeof(k)='integer' AND k > 0)
);
