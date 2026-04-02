drop table if exists entries;
create table entries (
  id integer primary key autoincrement,
  title text not null,
  words text not null
);

drop table if exists login;
create table login (
  id integer primary key autoincrement,
  username text not null,
  password text not null
);