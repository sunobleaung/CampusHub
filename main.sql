DROP TABLE if exists events;
CREATE TABLE events (
  id          INTEGER PRIMARY KEY AUTOINCREMENT,
  title       TEXT    NOT NULL,
  description TEXT,
  location    TEXT,
  event_date  TEXT,
  event_time  TEXT,
  category    TEXT    DEFAULT 'General',
  organizer   TEXT
);

drop table if exists login;
create table login (
  id integer primary key autoincrement,
  username text not null,
  password text not null,
  account_type text not null
);

drop table if exists saved_events;
create table saved_events (
  username text not null,
  id_of_event integer not null
);

