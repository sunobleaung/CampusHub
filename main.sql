drop table if exists events;
create table events (
  id integer primary key autoincrement,
  title text not null,
  words text not null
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
  id integer primary key autoincrement,
  username text not null,
  event_id integer not null,
  unique(username, event_id),
  foreign key(event_id) references events(id)
);