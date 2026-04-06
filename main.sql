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

drop table if exists saved_events;
create table saved_events (
  username text not null,
  id_of_event integer not null
);

