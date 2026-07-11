drop table if exists games;
drop table if exists users;

create table users (
  id integer primary key autoincrement,
  username text unique not null,
  password_hash text not null
);

create table games (
  id integer primary key autoincrement,
  user_id integer not null,
  picture text,
  title text not null,
  status text not null default 'Backlog',
  score integer,
  notes text,
  foreign key (user_id) references users(id)
);
