drop table if exists games;

create table games (
  id integer primary key autoincrement,
  title text not null,
  status text not null default 'Backlog',
  notes text
);
