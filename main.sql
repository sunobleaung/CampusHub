DROP TABLE if exists events;
CREATE TABLE events (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  title TEXT NOT NULL,
  description TEXT,
  location TEXT,
  event_date TEXT,
  event_time TEXT,
  category TEXT DEFAULT 'General',
  organizer TEXT,
  created_by TEXT,
  image TEXT DEFAULT 'default_event.png'
);

drop table if exists login;
create table login (
  id integer primary key autoincrement,
  username text not null,
  password text not null,
  account_type text not null
);

drop table if exists rsvps;
create table rsvps (
  username text not null,
  event_id integer not null,
  unique(username, event_id)
);

drop table if exists preferences;
create table preferences (
    username text not null,
    preference text not null
);

DROP TABLE if exists temp;
CREATE TABLE temp (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  title TEXT NOT NULL,
  description TEXT,
  location TEXT,
  event_date TEXT,
  event_time TEXT,
  category TEXT DEFAULT 'General',
  organizer TEXT,
  created_by TEXT,
  image TEXT DEFAULT 'default_event.png'
);
