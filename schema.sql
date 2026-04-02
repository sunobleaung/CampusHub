drop table if exists entries;

create table entries (
  id integer primary key autoincrement,
  title text not null,
  words text not null
);

DROP TABLE IF EXISTS events;

CREATE TABLE events (
  id          INTEGER PRIMARY KEY AUTOINCREMENT,
  title       TEXT NOT NULL,
  description TEXT NOT NULL DEFAULT '',
  location    TEXT NOT NULL DEFAULT '',
  event_date  TEXT NOT NULL,
  event_time  TEXT NOT NULL DEFAULT '',
  category    TEXT NOT NULL DEFAULT 'General',
  organizer   TEXT NOT NULL DEFAULT ''
);