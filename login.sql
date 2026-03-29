drop table if exists login;
create table login (
  id integer primary key autoincrement,
  username text not null,
  password text not null
);